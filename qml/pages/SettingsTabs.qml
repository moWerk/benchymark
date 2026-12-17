// SPDX-FileCopyrightText: 2026 Timo Könnecke <github.com/moWerk>
// SPDX-License-Identifier: GPL-3.0-or-later
//
// The settings page's two tabs, Silica's TabView as in BeatFork and Jolla Clock. TabView
// is private Silica API (fine for Chum, not for the store): the Jolla Store build installs
// store/SettingsTabs.qml, the same two tabs from public components, in this file's place.
// pages: two Components whose root is the tab's flickable.
import QtQuick 2.6
import Sailfish.Silica 1.0
import Sailfish.Silica.private 1.0

Item {
    id: host

    property var titles: []
    property var pages: []
    property int currentIndex: 0

    ListModel { id: titleModel }
    Component.onCompleted: {
        for (var i = 0; i < titles.length; i++) titleModel.append({ title: titles[i] })
    }

    TabView {
        id: tabs
        anchors.fill: parent
        currentIndex: host.currentIndex
        header: TabBar { model: titleModel }
        model: [firstTab, secondTab]
    }

    Component {
        id: firstTab
        TabItem {
            // the tab view sizes each tab by its implicit size
            implicitWidth: tabs.width
            implicitHeight: tabs.height - tabs.tabBarHeight
            flickable: firstLoader.item
            Loader {
                id: firstLoader
                anchors.fill: parent
                sourceComponent: host.pages[0]
            }
        }
    }
    Component {
        id: secondTab
        TabItem {
            implicitWidth: tabs.width
            implicitHeight: tabs.height - tabs.tabBarHeight
            flickable: secondLoader.item
            Loader {
                id: secondLoader
                anchors.fill: parent
                sourceComponent: host.pages[1]
            }
        }
    }
}
