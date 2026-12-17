# SPDX-FileCopyrightText: 2026 Timo Könnecke <github.com/moWerk>
# SPDX-License-Identifier: GPL-3.0-or-later
"""Static checks over the SailfishOS tree (qml/ and the C++ the .pro
builds), without building: the Qt 5.6 traps the host's tools let through,
translations, licence headers, the reviewer's map, the scene string and the
packaging names. The watch tree (src/main.qml, src/phases/, CMake) is not
checked. Run: python3 -m pytest -q tests/

Each test says which bug it exists to catch ("Planted-bug:"); it was
trusted only after failing against that bug planted on purpose."""

import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
APP = "harbour-benchymark"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def files(*globs):
    out = []
    for g in globs:
        out += sorted(ROOT.glob(g))
    return out


def pro_sources():
    """The C++ files the .pro builds (the watch's src/benchlog.h is not)."""
    pro = read(f"{APP}.pro").replace("\\\n", " ")
    names = []
    for var in ("SOURCES", "HEADERS"):
        for m in re.finditer(rf"^{var}\s*\+?=(.*)$", pro, re.M):
            names += m.group(1).split()
    return [ROOT / n for n in names]


QML = files("qml/*.qml", "qml/pages/*.qml", "qml/stages/*.qml")
JS = files("qml/**/*.js")
CPP = pro_sources()


def code(path):
    """A file's text without its // comments (a :// in a URL is kept)."""
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        cut = re.search(r"(?<!:)//", line)
        out.append(line[:cut.start()] if cut else line)
    return "\n".join(out)


def test_the_pro_files_exist():
    """The list the other tests read is the build's. Planted-bug: a typo in
    a .pro file name."""
    assert CPP and all(p.exists() for p in CPP)


# --- Qt 5.6 (Sailfish OS) traps ---

ES5_TRAPS = [
    (r"=>", "arrow function"),
    (r"\?\.", "optional chaining"),
    (r"\?\?", "nullish coalescing"),
    (r"`", "template literal"),
    (r"\blet\s", "let"),
    (r"\bconst\s", "const"),
]


@pytest.mark.parametrize("pattern,what", ES5_TRAPS)
def test_qml_javascript_is_es5(pattern, what):
    """Qt 5.6's V4 engine is ES5: newer syntax is a parse error on the phone
    that the host's qmllint accepts. Planted-bug: one arrow function."""
    hits = []
    for p in QML + JS:
        for i, line in enumerate(code(p).splitlines(), 1):
            if re.search(pattern, line):
                hits.append(f"{p.name}:{i}")
    assert not hits, what


def test_no_default_property_list():
    """Qt 5.6 cannot parse `default property list<T>`. Planted-bug: one."""
    hits = [p.name for p in QML if re.search(r"default\s+property\s+list<", code(p))]
    assert not hits


QT56_MISSING = [
    (r"\bRegularExpressionValidator\b", "RegularExpressionValidator (Qt 5.14)"),
    (r"\bQt\.labs\.", "Qt.labs modules the phone may not have"),
    (r"^\s*function on[A-Z]\w*\s*\(", "function onFoo() in Connections (Qt 5.15)"),
]


@pytest.mark.parametrize("pattern,what", QT56_MISSING)
def test_qml_types_the_phone_has(pattern, what):
    """The phone's Qt is 5.6; the host's qmllint knows newer types and
    syntax. Planted-bug: a RegularExpressionValidator in a page."""
    hits = [p.name for p in QML if re.search(pattern, code(p), re.M)]
    assert not hits, what


SILICA_PRIVATE_ALLOWED = {"SettingsTabs.qml"}  # the tabs; the store build replaces it, see the hints file


def test_silica_private_only_where_allowed():
    """Private Silica API changes without notice between releases.
    Planted-bug: import it in another page."""
    users = {p.name for p in QML if "Sailfish.Silica.private" in p.read_text(encoding="utf-8")}
    assert users <= SILICA_PRIVATE_ALLOWED


def test_qmllint():
    """qmllint of Qt 5 parses every QML file. Planted-bug: an unbalanced
    brace in one page."""
    lint = shutil.which("qmllint-qt5") or (
        "/usr/lib/qt5/bin/qmllint" if Path("/usr/lib/qt5/bin/qmllint").exists() else None)
    if not lint:
        pytest.skip("no Qt 5 qmllint")
    r = subprocess.run([lint] + [str(p) for p in QML], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


# --- one place for what the pages share ---

def test_scene_string_in_one_place():
    """The scene is stamped into every run and marks older ones; a copy
    missed at the next bump labels runs wrongly. Planted-bug: "sfos-2.3"
    written in ResultsView again."""
    hits = [p.name for p in QML + JS if re.search(r'"sfos-[\d.]+"', code(p))]
    assert hits == ["Common.qml"], hits


def test_shared_keys_declared_once():
    """A dconf key declared on two pages drifts (two defaults). Planted-bug:
    showHints declared again in SettingsPage."""
    seen = {}
    for p in QML:
        for key in re.findall(r'key:\s*"(/apps/[^"]+)"', code(p)):
            seen.setdefault(key, []).append(p.name)
    assert not {k: v for k, v in seen.items() if len(v) > 1}


def test_pages_that_use_common_make_one():
    """`common` is an id each page sets with `Common { id: common }`; a
    page without it fails only at run time on the phone. Planted-bug: drop
    it from ResultsView."""
    missing = [p.name for p in QML if re.search(r"\bcommon\.", code(p))
               and not re.search(r"Common\s*\{\s*id:\s*common\s*\}", code(p))]
    assert not missing, missing


# --- translations ---

def ids_in(paths):
    used = {}
    for p in paths:
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            for tid in re.findall(r'q[st]TrId\("([^"]+)"', line):
                used.setdefault(tid, f"{p.name}:{i}")
    return used


def test_every_qstrid_has_its_text_directly_above():
    """sailfishapp_i18n_idbased takes the English text from the //% line
    right above a qsTrId; without it the id itself shows in the UI. An id
    used in several places needs it above one of them. Planted-bug: put a
    blank line between a //% and its only qsTrId."""
    defined = set()
    for p in QML + JS + CPP:
        lines = p.read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines):
            for tid in re.findall(r'q[st]TrId\("([^"]+)"', line):
                for back in lines[max(0, i - 3):i][::-1]:
                    if not back.strip():
                        break
                    if back.strip().startswith("//%"):
                        defined.add(tid)
                        break
    used = ids_in(QML + JS + CPP)
    assert not {t: w for t, w in used.items() if t not in defined}


def test_translation_file_is_in_step():
    """translations/<app>.ts is what a translator starts from.
    Planted-bug: add a qsTrId without running lupdate."""
    ts = set(re.findall(r'<message id="([^"]+)"', read(f"translations/{APP}.ts")))
    used = set(ids_in(QML + JS + CPP))
    assert not used - ts, sorted(used - ts)
    assert not ts - used, sorted(ts - used)


# --- licence and the reviewer's map ---

def test_every_source_file_has_a_licence_header():
    """An SPDX line or a GPL header block in the first lines. Planted-bug:
    a new file without one."""
    missing = []
    for p in QML + JS + CPP + files("tools/*.py", "tests/*.py"):
        head = "".join(p.read_text(encoding="utf-8").splitlines(True)[:12])
        if "SPDX-License-Identifier" not in head and "General Public License" not in head:
            missing.append(p.relative_to(ROOT).as_posix())
    assert not missing


def test_every_source_file_is_in_the_review_hints():
    """review-and-architecture-hints.md is the map a reviewer reads first.
    Planted-bug: add a stage without naming it there."""
    hints = read("review-and-architecture-hints.md")
    missing = [p.relative_to(ROOT).as_posix() for p in QML + JS + CPP if p.stem not in hints]
    assert not missing


# --- version and packaging ---

def spec_version():
    return re.search(r"^Version:\s*(\S+)$", read(f"rpm/{APP}.spec"), re.M).group(1)


def test_the_shown_version_is_the_specs():
    """The page header shows "v" + appVersion, which main.cpp takes from
    the .pro's VERSION, which the spec passes. Planted-bug: drop VERSION
    from the spec's %qmake5 line (the app then shows v1.0.0)."""
    assert re.search(r"^%qmake5 VERSION=%\{version\}$", read(f"rpm/{APP}.spec"), re.M)
    assert "DEFINES += APP_VERSION=" in read(f"{APP}.pro")
    assert 'QStringLiteral("appVersion"), QStringLiteral(APP_VERSION)' in read("src/main.cpp")
    assert '"v" + appVersion' in read("qml/pages/MainPage.qml")


def test_changelog_and_disclosure_name_the_specs_version():
    """The newest released entry of CHANGELOG.md and the current release
    of LLMGD.md are the spec's version. Planted-bug: bump the spec alone."""
    v = spec_version()
    released = re.findall(r"^## (\d+\.\d+\.\d+)", read("CHANGELOG.md"), re.M)
    assert released and released[0] == v
    assert re.search(r"^## Current release: " + re.escape(v) + r"$", read("LLMGD.md"), re.M)


def test_desktop_and_sailjail_agree_with_the_app():
    """The .desktop names, the sailjail section and main.cpp's organisation
    and application name must agree, or the sandbox gives the app another
    data directory and dconf path. Planted-bug: a typo in ApplicationName."""
    desktop = read(f"{APP}.desktop")
    for key in ("Exec", "Icon"):
        assert re.search(rf"^{key}={APP}$", desktop, re.M), key
    assert "X-Nemo-Application-Type=silica-qt5" in desktop
    main = read("src/main.cpp")
    org = re.search(r'setOrganizationName\(QStringLiteral\("([^"]+)"\)\)', main).group(1)
    name = re.search(r'setApplicationName\(QStringLiteral\("([^"]+)"\)\)', main).group(1)
    assert re.search(rf"^OrganizationName={re.escape(org)}$", desktop, re.M)
    assert re.search(rf"^ApplicationName={re.escape(name)}$", desktop, re.M)
    assert name == APP
    assert re.search(rf"^Name:\s+{APP}$", read(f"rpm/{APP}.spec"), re.M)
    assert re.search(rf"^TARGET = {APP}$", read(f"{APP}.pro"), re.M)


def test_sailjail_asks_only_for_pictures():
    """Pictures, for the share image; nothing else. Planted-bug: add Camera."""
    perms = re.search(r"^Permissions=(.*)$", read(f"{APP}.desktop"), re.M).group(1)
    assert set(filter(None, perms.split(";"))) == {"Pictures"}
