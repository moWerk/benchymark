// SPDX-FileCopyrightText: 2026 Timo Könnecke <github.com/moWerk>
// SPDX-License-Identifier: GPL-3.0-or-later
//
// What several pages share, kept in one place so they cannot drift: the
// scene version, the dconf keys more than one page reads, and two text
// helpers. Each page makes its own `Common { id: common }`.
import QtQuick 2.6
import Nemo.Configuration 1.0

QtObject {
    // Stamped into every result; runs of another scene do not compare
    // (what each scene changed: MainPage's sceneVersion).
    readonly property string sceneVersion: "sfos-2.3"

    // "Show stages moving" (MainPage, SettingsPage)
    property ConfigurationValue showMotion: ConfigurationValue {
        key: "/apps/harbour-benchymark/showMotion"
        defaultValue: true
    }
    // the start page's hints (MainPage, SettingsPage)
    property ConfigurationValue showHints: ConfigurationValue {
        key: "/apps/harbour-benchymark/showHints"
        defaultValue: true
    }
    // what each score counts, under its row (ResultsView, SettingsPage)
    property ConfigurationValue showScoreAbout: ConfigurationValue {
        key: "/apps/harbour-benchymark/showScoreAbout"
        defaultValue: true
    }
    // the system details the results leave out, a JSON list of keys
    // (ResultsView, SettingsPage)
    property ConfigurationValue hiddenDetails: ConfigurationValue {
        key: "/apps/harbour-benchymark/hiddenDetails"
        defaultValue: "[]"
    }

    function clockText(seconds) {
        var t = Math.max(0, Math.round(seconds))
        var two = function (n) { return (n < 10 ? "0" : "") + n }
        return Math.floor(t / 3600) + ":" + two(Math.floor(t / 60) % 60) + ":" + two(t % 60)
    }

    readonly property var modeNames: ({
        //% "Run once"
        once: qsTrId("id-run-once"),
        //% "Run one hour"
        hour: qsTrId("id-run-hour"),
        //% "Run in loop"
        loop: qsTrId("id-run-loop")
    })
}
