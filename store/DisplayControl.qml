// SPDX-FileCopyrightText: 2026 Timo Könnecke <github.com/moWerk>
// SPDX-License-Identifier: GPL-3.0-or-later
//
// The Jolla Store build's qml/pages/DisplayControl.qml: the store does not allow apps to
// set or read the display brightness, so Run one hour runs at the user's brightness and
// the results do not name it.
import QtQuick 2.6

Item {
    readonly property bool canSet: false
    function setForRun(percent) { return false }
    function restore() { }
    function currentPercent() { return -1 }
}
