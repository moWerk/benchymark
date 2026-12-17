// SPDX-FileCopyrightText: 2026 Timo Könnecke <github.com/moWerk>
// SPDX-License-Identifier: GPL-3.0-or-later
//
// The display for Run one hour: 50 % with automatic brightness off, so drains compare
// (the author, 2026-10-18). The user's values are kept in the settings until they are
// back, so a killed run restores them at the next start. Not in the Jolla Store build:
// the store refuses org.nemomobile.systemsettings, so that build installs
// store/DisplayControl.qml, which cannot set the display, in this file's place.
import QtQuick 2.6
import Nemo.Configuration 1.0
import org.nemomobile.systemsettings 1.0

Item {
    id: control

    // whether this build can set the brightness for a run
    readonly property bool canSet: true

    // sets the brightness to percent of the maximum, automatic off; false if it could not
    function setForRun(percent) {
        if (!displaySettings.populated || displaySettings.maximumBrightness <= 0) return false
        if (savedDisplay.value === "")
            savedDisplay.value = JSON.stringify({
                brightness: displaySettings.brightness,
                auto: displaySettings.autoBrightnessEnabled,
                als: displaySettings.ambientLightSensorEnabled })
        displaySettings.autoBrightnessEnabled = false
        displaySettings.ambientLightSensorEnabled = false
        displaySettings.brightness = Math.max(1, Math.round(displaySettings.maximumBrightness * percent / 100))
        return true
    }
    // puts back what setForRun changed, if anything is kept
    function restore() {
        if (savedDisplay.value === "" || !displaySettings.populated) return
        try {
            var d = JSON.parse(savedDisplay.value)
            displaySettings.ambientLightSensorEnabled = d.als
            displaySettings.autoBrightnessEnabled = d.auto
            displaySettings.brightness = d.brightness
        } catch (e) {
            console.warn("Benchymark: saved display settings unreadable: " + e)
        }
        savedDisplay.value = ""
    }
    // the brightness now, in percent of the maximum, or -1 when unknown
    function currentPercent() {
        return displaySettings.maximumBrightness > 0
                ? Math.round(displaySettings.brightness * 100 / displaySettings.maximumBrightness) : -1
    }

    ConfigurationValue {
        id: savedDisplay
        key: "/apps/harbour-benchymark/savedDisplay"
        defaultValue: ""
    }
    DisplaySettings {
        id: displaySettings
        // a run that was killed before it could put the display back
        onPopulatedChanged: control.restore()
    }
}
