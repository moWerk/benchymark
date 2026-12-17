# Review and architecture hints: Benchymark for SailfishOS

For anyone reviewing the `sailfishos` branch: where the code comes from, which files are live, what is worth reading and what is boilerplate.

## Where the code comes from

Benchymark is the author's AsteroidOS rendering benchmark (`master`, Qt 6, built with CMake and bitbake). The `sailfishos` branch rebuilt it for SailfishOS phones (Qt 5.6, qmake, Silica) from 1.0.0 on; its commits are the port, each ending with an LLMGD line that grades it. `LLMGD.md` says what happened per release, `CHANGELOG.md` what changed, the README how it measures and what the devices scored.

The SailfishOS version was written by an LLM (Claude), directed and tested by the author, who has not read the code line by line. Everything here is a prototype until a reviewer owns it.

## Which tree is live

The `.pro` builds only `src/*.cpp`, `src/*.h` (the ones named in `harbour-benchymark.pro`) and installs `qml/`. The watch build still sits on this branch, shared history with `master`, and nothing of it reaches the RPM:

- `CMakeLists.txt`, `src/CMakeLists.txt`, `benchymark.in`, `benchymark.desktop.template`, `benchymark.svg`, `packaging/benchymark.bb`, `.gitignore` (the watch's);
- `src/main.qml` and the 12 files in `src/phases/`, the watch's QML (Qt 6);
- `src/benchlog.h` (lowercase, the watch's; the phone's is `src/BenchLog.h`);
- `src/*.frag` and `src/*.qsb`, the watch's shaders (the phone's are GLSL ES 1.00 inline in `qml/stages/`);
- `i18n/` (the watch's translations; the phone's English source is `translations/harbour-benchymark.ts`).

`src/benchy-mesh.js` is the watch's mesh table; `tools/mesh_to_header.py` turns it into `src/benchymesh.h` for the phone.

## Architecture

Line counts as of the Unreleased entry in `CHANGELOG.md`.

### C++ (`src/`)

- `main.cpp` (121): registers the `Benchymark 1.0` types, the context properties (`FrameCounter`, `appVersion`, the architectures) and the test hooks; quits through Qt on SIGTERM so a run cut short is saved.
- `Offscreen.*` (372 + 153): `OffscreenRun`, a graphics stage drawn into its own framebuffer through `QQuickRenderControl`, as fast as the device can, on the fixed 720 × 1600 canvas; the screen shows a copy of its frames. Also the `SFOS_OFFSCREEN_TEST` self-test.
- `Wireframe.*` (245 + 59): the 3DBenchy wireframe as a scene graph item; since 2.3 the boats are projected on the GPU. `benchymesh.h` (128) is generated.
- `BufferRead.*`: the three table stages (UBO, SSBO, texture), raw OpenGL ES 3.x, since `ShaderEffect` cannot bind buffers; a QQuickItem drawing into its own framebuffer object in `updatePaintNode` (public API only, for the Jolla Store).
- `SystemBench.*` (294 + 127): the CPU prime, memory and storage engines, in threads so the drawing does not wait.
- `Dots.*` (171 + 76): the dot field the system stages draw on.
- `FrameCounter.h` (145): frames the window actually presented, the refresh rate, the GL renderer.
- `BenchLog.h` (412): writes and reads the runs (`runs/run-<start>.json` in the app's data directory), the share picture's folder, the battery and throttling readings, the GPU clock probe.

### QML (`qml/`)

- `harbour-benchymark.qml` (20): the window and the cover.
- `pages/MainPage.qml` (1111): the whole run: the stage list, the run modes, the sequence of stages, the scoring, the run's JSON. Its `sceneVersion` comment is the history of the scenes.
- `pages/Common.qml` (51): what several pages share: the scene version, the dconf keys two pages read, `clockText()` and the run mode names. Each page makes its own instance.
- `pages/ResultsView.qml` (635): one run's results drawn from its JSON, on the page and off screen for Share. `pages/ResultsPane.qml` (219) adds the pulley and Share, `pages/ResultsPage.qml` (21) shows a saved run.
- `pages/SettingsPage.qml` (about 285): Settings and the saved runs as two tabs. `pages/SettingsTabs.qml`: the tabs, Silica's private `TabView`; the Jolla Store build installs `store/SettingsTabs.qml`, the same two tabs from public components with TabBar's metrics. `pages/DisplayControl.qml`: the 50 % display of Run one hour through `org.nemomobile.systemsettings`; the store build installs `store/DisplayControl.qml`, which cannot set it. `pages/ComparePage.qml` (143): two saved runs side by side.
- `stages/`: one file per stage. The graphics stages `BenchyLow`, `BenchyHigh`, `Glow`, `ShaderLow`, `ShaderHigh`, `BufferStage` (with `BufferUbo`, `BufferSsbo`, `BufferTexture`), `Overdraw`, `Cascade`, `Icons`; the system stages `CpuPrime`, `CpuPrimeSingle`, `Memory`, `OneMillion` (with the worker `counter.js`), `Storage`. `Motion.js` moves the stages by measured time, `Ramp.js` is the AsteroidOS colour ramp.

## Read these first

1. `src/Offscreen.cpp`: how a graphics stage is measured. The README's "Scores that compare across devices (2.2)" says why.
2. `MainPage.qml`: the run sequence, the two loads that take turns, the score and its spread.
3. `src/SystemBench.cpp`: the system stages.
4. `src/Wireframe.cpp`: the boat.

## Skim

Icons, `qml/images/`, translations, packaging, the watch tree above, `results/` (run files behind the README's tables), `screenshots/` and `store/`.

## Worth questioning

- Test hooks read environment variables and are in the release binary on purpose; the author's device scripts run them on installed packages:
  - `SFOS_SELFTEST_RUN=<stage index>` runs one stage at start (-2 all ticked ones), `SFOS_SELFTEST_STOP=<s>` ends it after that many measured seconds;
  - `SFOS_SELFTEST_SHARE=1` saves the share picture as `share-test.png` (and a copy in Pictures/Screenshots);
  - `SFOS_SELFTEST_PAGE=settings|runs|compare` opens that page;
  - `SFOS_OFFSCREEN_TEST=<stage file>:<load>,...[:<warm ms>:<measure ms>]` measures one graphics stage off screen and quits.
- Jolla Store: the validator (5.1.0.11) refuses the `Sailfish.Silica.private` import (the tabs), `org.nemomobile.systemsettings` (Run one hour sets the display to 50 % with automatic brightness off) and the `sailfishshare-components` and `nemo-qml-plugin-systemsettings` Requires, and it wants a build on the 5.1 target. The store build (`mb2 -t SailfishOS-5.1.0.11-aarch64 build -- --with store`) swaps `SettingsTabs.qml` and `DisplayControl.qml` for their `store/` versions and drops the two Requires; Run one hour then runs at the user's brightness and says so in its hint, and the results name no brightness.
- `MainPage.qml` is over a thousand lines: page, run sequence and scoring in one file.
- The stages draw on a fixed 720 × 1600 canvas; on screen it is scaled. The run screen's black and white over the canvas are intended, not missed theme colours.
- The other dconf keys (`skipped`, `mode`, the old `loop`, `savedDisplay`, `runsImported`) live in `MainPage.qml` only.

## How it was tested

What `LLMGD.md`, the commit messages and the README record:

- 2.2.0: two full runs back to back on a Sony Xperia XA2 (4.4, armv7hl), the Jolla Tablet (4.6, i486) and the Jolla C2 (5.1, aarch64), plus the cases listed in `LLMGD.md`.
- 2.3.0: one full run per device on 2026-11-19 on the Jolla Phone 2026, Jolla C2, Jolla Tablet, Xperia XA2, Xperia X and Nexus 5, and three runs on two F(x)tec Pro¹-X; the run files are in `results/mosen/`.
- Not checked: see "What was not checked (as of 2.2.0)" in `LLMGD.md`; 2.3.0 has since run on the Jolla Phone 2026 (MediaTek).

`tests/test_static.py` (run: `python3 -m pytest -q tests/`) checks without building: qmllint (Qt 5) on every QML file of `qml/`, no ES6+ or Qt 5.15 syntax, no `default property list<T>`, `Sailfish.Silica.private` only in `SettingsPage.qml`, every `qsTrId` with its `//%` text and the `.ts` in step, a licence header in every source file, every phone QML, JS and C++ file named in this file, the scene string only in `Common.qml`, and the `.desktop`, sailjail, `.pro` and spec names in agreement with `main.cpp`. The watch tree is outside these checks. There are no behaviour tests.
