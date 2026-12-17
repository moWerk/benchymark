# Benchymark for SailfishOS: LLM disclosure

**AIRating V.** Benchymark for SailfishOS was written by an LLM (Claude), directed by its
author, mosen (moWerk), who decided what it measures, how it looks and what is released, and
who tested every release on his own devices. He has not read the code line by line. This page
says what happened inside the V, graded with [LLMGD](https://github.com/moWerk/llmgd-specs)
(v0.3), so a reviewer knows what to trust and where to look.

## Current release: 2.3.1

2.3.1 (2026-12-17) adds a Jolla Store build and moves the Table stages off
QQuickFramebufferObject onto public API, graded LLMGD-2 in its commits. The author
tested the store build of 2.3.0 on the Jolla Phone 2026 (screenshots, Share); the Table stages
scored within 1 % of 2.3.0 there, two alternating runs each. The armv7hl build passed the
store validator but has not run on a device.

## 2.3.0


2.3.0 (2026-11-12) adds four code changes to 2.2.0, each graded in its own commit as
LLMGD-3 (A3, flags U and T): the boats projected on the GPU
([c69ce38](https://github.com/moWerk/benchymark/commit/c69ce38)), the One million worker
([edd31c5](https://github.com/moWerk/benchymark/commit/edd31c5)), the table corners from
a vertex buffer ([35fcb7d](https://github.com/moWerk/benchymark/commit/35fcb7d)) and the
"soc" thermal zone left out ([4613f95](https://github.com/moWerk/benchymark/commit/4613f95)).
The release commit itself (version, scene, README) was graded LLMGD-2 before any 2.3.0 run;
the author's devices ran it on 2026-11-19 (the README's table, the run files in
`results/mosen/`). The release as a whole has not been graded again.

## 2.2.0, the method release

```
Disclosure: LLMGD-2 · origin O1 (audit, method change and fixes by the LLM; the author's call to rework for good and his design calls; tested on three devices; self-graded)
LLMGD: v0.3; assurance=A2; flags=T; origin={O0:.2,O1:.8}; origin_headline=O1; scope=release(code+packaging+docs); graded-by=claude-opus-5-5; retrieval=author-side
```

- **T, tested:** two full runs back to back on a Sony Xperia XA2 (4.4, armv7hl), the Jolla
  Tablet (4.6, i486) and the Jolla C2 (5.1, aarch64), within ±1 % on nearly every stage;
  also a run closed mid-stage, a stage sent to the background, Run one hour closed early,
  a GPU without OpenGL ES 3.1, the Settings, Results and Compare pages, Share image, a
  storage run.
- **U, understood: not claimed for 2.2.0.** The audit that found the measuring flaw and
  the new method came from the LLM; the author's part was the call to rework for good
  rather than patch, and the design calls. Earlier releases, where he caught errors
  himself, were graded A3 (below). The first verdict is the published one.
- **R, read: no.** The expected state for machine-written code; control was exercised by
  testing and by the author's corrections, not by reading the diff.
- **X, external review: none yet.**

## Earlier releases, as published

| Release | Label | Origin | Flags |
|---|---|---|---|
| 2.1.0 | LLMGD-3 | O1 | U, T |
| 2.0.1 | LLMGD-0 | O1 | none (built from files a tester shared, not run on MediaTek) |
| 2.0.0 | LLMGD-3 | O1 | U, T |
| 1.3.0 | LLMGD-3 | O1 | U, T |
| 1.2.1 | LLMGD-2 | O1 | U (not run on an affected device) |
| 1.2.0 | LLMGD-3 | O1 | U, T |
| 1.1.0 | LLMGD-3 | O1 | U, T |
| 1.0.0 | LLMGD-3 | O1 | U, T |

All labels are self-graded by the same LLM that wrote the code (author-side). An
independent grading is the only thing that removes that conflict.

## What was not checked (as of 2.2.0)

A MediaTek device, the Xiaomi Pad 6 (hybris), 90/120 Hz panels, light ambiences, a full
disk, a loop run longer than five minutes with the 2.2 measuring. The code has no
behaviour tests (`tests/test_static.py` checks the sources without running them); testing
means builds and runs on the devices above.

## Review readiness

What of the [practice](https://github.com/moWerk/llmgd-specs/blob/main/PRACTICE.md) this
branch follows, so a review spends its time on the code:

- **Commits:** all 56 commits of the `sailfishos` branch since the port began end with an
  LLMGD line, and most say what was tested, e.g.
  [5230d96](https://github.com/moWerk/benchymark/commit/5230d96). Only a few name what
  was *not* checked.
- **Releases:** each [release](https://github.com/moWerk/benchymark/releases) lists its
  RPMs per architecture, what was tested on which devices and versions, what was not,
  and its label.
- **README:** the [SailfishOS section](https://github.com/moWerk/benchymark/tree/sailfishos#sailfishos)
  says who did what and carries the port's label; the run files behind its result table
  are in [`results/mosen/`](https://github.com/moWerk/benchymark/tree/sailfishos/results/mosen).
- **Reviewer's entry point:** [`review-and-architecture-hints.md`](review-and-architecture-hints.md);
  static checks in `tests/test_static.py`; the version history in `CHANGELOG.md`.
- **Not yet:** a "What was checked, and what was not" section in the README, "Superseded by" links on
  older releases. The history has not been refactored (PRACTICE §10).

Where to start reading: off-screen measuring in `src/Offscreen.cpp`, the system stages in
`src/SystemBench.cpp`, the boat in `src/Wireframe.cpp`, stages and pages in `qml/`.
