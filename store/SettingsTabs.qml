// SPDX-FileCopyrightText: 2026 Timo Könnecke <github.com/moWerk>
// SPDX-License-Identifier: GPL-3.0-or-later
//
// The Jolla Store build's qml/pages/SettingsTabs.qml: the store refuses Silica's private
// TabView, so the two tabs are built from public components with TabBar's own metrics
// (Silica's private/TabBar.qml and TabButton.qml, vanilla style): titles in the large font
// either side of the centre, a paddingMedium from it, the current one in the highlight
// colour with a line under it, the other in the primary colour, the colours following a
// swipe. A tap on a title or a swipe changes the tab.
import QtQuick 2.6
import Sailfish.Silica 1.0

Item {
    id: host

    property var titles: []
    property var pages: []
    property int currentIndex: 0

    // how far the swipe is from the first tab to the second, 0 to 1
    readonly property real _progress: view.width > 0 ? Math.max(0, Math.min(1, view.contentX / view.width)) : 0

    Item {
        id: bar
        width: parent.width
        height: Theme.itemSizeLarge

        // TabBar's layout for two tabs: the two titles with 2 x paddingMedium between them,
        // centred as a pair
        readonly property real firstWidth: buttons.count > 0 ? buttons.itemAt(0).label.implicitWidth : 0
        readonly property real secondWidth: buttons.count > 1 ? buttons.itemAt(1).label.implicitWidth : 0
        readonly property real split: width / 2 + (firstWidth - secondWidth) / 2

        Repeater {
            id: buttons
            model: host.titles
            MouseArea {
                id: button
                x: index === 0 ? 0 : bar.split
                width: index === 0 ? bar.split : bar.width - bar.split
                height: bar.height
                onClicked: view.currentIndex = index

                readonly property real nearness: index === 0 ? 1 - host._progress : host._progress
                readonly property alias label: title

                Label {
                    id: title
                    x: index === 0 ? parent.width - width - Theme.paddingMedium : Theme.paddingMedium
                    anchors.verticalCenter: parent.verticalCenter
                    text: modelData
                    font.pixelSize: Theme.fontSizeLarge
                    color: button.pressed && button.containsMouse ? Theme.highlightColor
                         : Qt.tint(Theme.primaryColor, Qt.rgba(Theme.highlightColor.r, Theme.highlightColor.g,
                                                                Theme.highlightColor.b, button.nearness))
                }
            }
        }

        // the line under the current title, moving with the swipe
        Rectangle {
            readonly property Item from: buttons.count > 0 ? buttons.itemAt(0) : null
            readonly property Item to: buttons.count > 1 ? buttons.itemAt(1) : null
            visible: from !== null && to !== null
            x: visible ? (from.x + from.label.x) * (1 - host._progress) + (to.x + to.label.x) * host._progress : 0
            width: visible ? from.label.width * (1 - host._progress) + to.label.width * host._progress : 0
            y: visible ? from.label.y + from.label.height + Theme.paddingMedium : 0
            height: Math.max(1, Math.round(Theme.pixelRatio * 2))
            color: Theme.highlightColor
        }
    }

    SilicaListView {
        id: view
        anchors { top: bar.bottom; left: parent.left; right: parent.right; bottom: parent.bottom }
        orientation: ListView.Horizontal
        snapMode: ListView.SnapOneItem
        highlightRangeMode: ListView.StrictlyEnforceRange
        boundsBehavior: Flickable.StopAtBounds
        highlightMoveDuration: 300
        clip: true
        model: host.pages.length
        currentIndex: host.currentIndex
        onCurrentIndexChanged: host.currentIndex = currentIndex

        delegate: Loader {
            width: view.width
            height: view.height
            sourceComponent: host.pages[index]
        }
    }
}
