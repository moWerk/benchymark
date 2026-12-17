# Changelog: Benchymark for SailfishOS

Newest first. The SailfishOS versions of the `sailfishos` branch, tagged
`sfos-v<version>` on GitHub; the AsteroidOS watch app has its own versions.
The README has the measuring method and the results per version.

## 2.3.1 (2026-12-17), scene sfos-2.3

Nothing changes on screen or in the results of the GitHub build.

- A Jolla Store build (`mb2 build -- --with store`): the Settings tabs
  from public Silica parts instead of the private TabView
  (`store/SettingsTabs.qml`), and Run one hour at the user's own
  brightness, since the store refuses the brightness control
  (`store/DisplayControl.qml`); the sharing and system settings Requires
  are left out.
- The Table stages draw through a plain QQuickItem with its own
  framebuffer object instead of QQuickFramebufferObject, whose Renderer
  Sailfish's Qt 5.6 exports as private API (the store's validator refused
  the armv7hl build for it). The same GL work at the same point of the
  frame, so their scores stay comparable: on the Jolla Phone 2026 the
  three stages scored within 1 % of 2.3.0, run twice each, alternating.
- `qml/pages/Common.qml` holds the scene version, the four dconf keys that
  two pages read, `clockText()` and the run mode names, each written once.
- Licence lines for the stage scripts and the tools; comments name the
  author.
- `tests/test_static.py`, `review-and-architecture-hints.md`, this
  changelog, a Credits section for the SailfishOS version in the README.

## 2.3.0 (2026-11-12), scene sfos-2.3

- The Benchy boats are projected on the GPU.
- One million: a worker that never waits for the page.
- Table stages draw their corners from a vertex buffer.
- Temperature leaves out a thermal zone named just "soc".
- Scores change on every device, so runs are stamped `sfos-2.3`; older runs
  are marked as another scene.

## 2.2.0 (2026-10-19), scene sfos-2.2

- Every graphics stage draws off screen on one 720 × 1600 canvas, with the
  same load on every device, as fast as the device can (after the audit of
  2026-10-19 found that on-screen frame rates carry the refresh cap and a
  fixed compositing cost).
- A score from two loads that take turns, with their own uncertainty;
  Compare two saved runs.
- Stages move by measured time; one description per stage; Text scale and
  Text reraster dropped (16 stages).
- Start run in the pulley and on the button; the run is saved on SIGTERM.

## 2.1.0 (2026-10-19)

- Saved runs, listed on a second tab of the settings; a GPU clock probe list.

## 2.0.1 (2026-10-18)

- The GPU clock on MediaTek (Jolla Phone).

## 2.0.0 (2026-10-18), scene sfos-2.0

- A fixed render size and calibrated loads with a score (C2 = 100), instead
  of frames per second at the screen's own resolution.
- Table stages from UBO, SSBO and texture reads.
- Pulley menus and a settings page with switchable system details; score
  lines open on a tap; the share picture is the whole page.
- The untagged 1.3.1 and 1.4.0 builds led to this release.

## 1.3.0 (2026-10-18)

- GL version and one fact a line in the results header; kernel and device
  beside the page header.
- Run one hour runs the display at 50 % brightness.

## 1.2.1 (2026-10-18)

- Temperature on kernels that report whole degrees.

## 1.2.0 (2026-10-18)

- Run one hour; kernel version, battery drain, CPU clock and throttling
  curves; exact runtime.

## 1.1.0 (2026-10-17)

- CPU single core stage, temperature curve, Share.

## 1.0.0 (2026-10-17)

- First SailfishOS version: the watch's rendering stages and the 3DBenchy
  wireframe on the phone, plus CPU, memory and storage stages.
