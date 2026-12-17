# Jolla Store listing: Benchymark

In the order of the Harbour form. Text fields are plain text.

## Title (10/30)

Benchymark

## Description (DRAFT, the author edits)

The first benchmark app for SailfishOS: what your phone's graphics, CPU and memory can really do, with scores that compare across devices.

Tick the stages you want and start. Benchy, the boat 3D printers are tested with, spins as a wireframe the phone draws itself, followed by shaders, overdraw, a cascade of squares, an icon storm and more. Then come the system stages: CPU, memory and storage. Every phone draws the same fixed work on the same 720 x 1600 canvas, off screen and as fast as it can, so a score does not depend on the screen size or the refresh rate.

Three run modes: Run once, for comparable results. Run one hour, a defined battery and temperature test that ends at exactly 1:00:00. Run in loop, until you tap, to find overheating and throttling.

The results list the device, OS, GPU and every stage's score with its unit, plus curves for temperature, battery and clock speeds over the whole run. Every run is kept, two runs can be compared side by side, and Share sends the result card as an image.

In this store version Run one hour keeps your own display brightness: set the same one for every run you compare.

Open source (GPL-3.0): github.com/moWerk/benchymark (sailfishos branch)
The SailfishOS port was written with an AI assistant, directed and tested by the author. Details in the repository.

## Summary (DRAFT)

Graphics, CPU and memory benchmark with scores that compare across devices.

## Recent changes (DRAFT)

First release in the Jolla Store.

## Category

Utilities

## Binaries

The store build, not the GitHub release asset (that one also sets the brightness for Run one
hour and uses Silica's private tab view, which the store refuses):
/srv/build/sailfish-sdk/out/keep/benchymark-store-2.3.1/harbour-benchymark-2.3.1-1.aarch64.rpm
/srv/build/sailfish-sdk/out/keep/benchymark-store-2.3.1/harbour-benchymark-2.3.1-1.armv7hl.rpm
(aarch64 built with `mb2 -t SailfishOS-5.1.0.11-aarch64 build -- --with store`, armv7hl with the SailfishOS-4.5.0.18-armv7hl target, both from c919709; passed
rpmvalidation on the 5.1.0.11-aarch64 and 4.5.0.18-armv7hl targets, 2026-12-17)

## Device type

Phone (tested on the Jolla Phone 2026)

## Icon (172x172 png)

https://raw.githubusercontent.com/moWerk/benchymark/sailfishos/store/icon-172x172.png

## Screenshots (1 to 3, at least 1080 px wide)

1. https://raw.githubusercontent.com/moWerk/benchymark/sailfishos/store/screenshot-start-2.3.0-jp26-1080x2378.jpg
2. https://raw.githubusercontent.com/moWerk/benchymark/sailfishos/store/screenshot-benchy-large-2.3.0-jp26-1080x2378.jpg
3. https://raw.githubusercontent.com/moWerk/benchymark/sailfishos/store/screenshot-results-2.3.0-jp26-1080x2378.jpg

Spare: https://raw.githubusercontent.com/moWerk/benchymark/sailfishos/store/screenshot-shader-heavy-2.3.0-jp26-1080x2378.jpg

Taken by the author on the Jolla Phone 2026 with the store build (1032 x 2272, 2026-12-17):
the start page, Benchy large running, the top of a results page. Scaled by 1.047 to the
1080 px width the form asks for.

## Cover image (1080x540)

https://raw.githubusercontent.com/moWerk/benchymark/sailfishos/store/cover-1080x540.jpg

The author's image (benchy-banner-wide.jpg, 1792 x 1008): the wireframe Benchy on a neon
grid. A centred 1792 x 896 band, scaled to 1080 x 540.
