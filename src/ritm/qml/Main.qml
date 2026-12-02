pragma ComponentBehavior: Bound
import QtQuick
import QtQuick.Controls
import QtQuick.Dialogs
import QtQuick.Layouts

ApplicationWindow {
    id: window

    component UiCheck: RitmCheckBox { appearance: window.appearance }
    component UiSpin: RitmSpinBox { appearance: window.appearance }
    component UiTool: RitmButton { appearance: window.appearance; compact: true; quiet: true }
    component UiFooter: RitmDialogFooter { appearance: window.appearance }
    property var connection: null
    property var assistant: null
    property var planner: null
    property var companion: null
    property var updates: null
    property var desktop: null
    required property var backend
    property alias appearance: uiAppearance
    Connections {
        target: window.updates
        function onOffered() { updateDialog.open(); }
    }
    EditorDialog {
        id: updateDialog
        objectName: "updateDialog"
        parent: Overlay.overlay
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(500), window.width - 32)
        title: qsTr("Доступно обновление Ритма")
        modal: true
        ColumnLayout {
            anchors.fill: parent
            spacing: 12
            Label {
                Layout.fillWidth: true
                text: qsTr("Вышла версия %1. Открыть страницу выпуска на GitHub? Там можно скачать обновление для своей системы.").arg(window.updates ? window.updates.version : "")
                textFormat: Text.PlainText
                wrapMode: Text.Wrap
                color: window.appearance.colors.text
            }
            RitmButton {
                appearance: window.appearance
                objectName: "openUpdateRelease"
                text: qsTr("Открыть выпуск")
                onClicked: { if (window.updates.openRelease()) updateDialog.close(); }
            }
            RitmButton {
                appearance: window.appearance
                objectName: "postponeUpdate"
                text: qsTr("Позже")
                onClicked: updateDialog.close()
            }
            RitmButton {
                appearance: window.appearance
                objectName: "skipUpdateVersion"
                text: qsTr("Пропустить эту версию")
                onClicked: { window.updates.skipVersion(); updateDialog.close(); }
            }
        }
    }
    Appearance {
        id: uiAppearance
        objectName: "uiAppearance"
        reduceMotion: window.companion ? !!window.companion.state.reduce_motion : false
        themeKey: window.backend.appearance.theme
        scale: window.backend.appearance.scale / 100
    }
    objectName: "mainWindow"
    width: 1120
    height: 780
    minimumWidth: 640
    minimumHeight: 480
    visible: true
    title: qsTr("Ритм — задачи")
    color: window.appearance.colors.background
    font.family: "Sans Serif"
    font.pixelSize: window.appearance.dp(14)
    palette.highlight: window.appearance.colors.accentFill
    palette.button: window.appearance.colors.raised
    palette.buttonText: window.appearance.colors.text
    palette.brightText: window.appearance.colors.text
    palette.text: window.appearance.colors.text
    palette.windowText: window.appearance.colors.text
    palette.accent: window.appearance.colors.accent
    palette.highlightedText: window.appearance.colors.onAccent
    palette.light: window.appearance.colors.raised
    palette.mid: window.appearance.colors.border
    palette.dark: window.appearance.colors.border
    palette.shadow: window.appearance.colors.shadow ?? window.appearance.colors.background
    palette.base: window.appearance.colors.surface
    palette.window: window.appearance.colors.surface
    palette.placeholderText: window.appearance.colors.muted
    property var current: window.backend.detail
    property var activeFocus: window.backend.focus
    property bool hasTask: !!current.id
    readonly property bool sidebarVisible: backend.appearance.panel === "left" && width >= appearance.dp(1040) && height >= appearance.dp(510)
    readonly property bool topNavigation: !sidebarVisible
    readonly property real sidebarWidth: sidebarVisible ? appearance.dp(184) : 0
    property bool narrow: width - sidebarWidth < appearance.dp(850)
    readonly property bool compactLayout: appearance.usesSharedStyle && narrow
    readonly property bool inlinePomodoro: compactLayout && width - appearance.dp(24) < appearance.dp(700)
    readonly property real workspaceDialogMargin: appearance.dp(narrow ? 12 : 24)
    property bool detailOpen: true
    property string page: "tasks"
    onPageChanged: backend.setGardenVisible(window.visible && page === "garden")
    onVisibleChanged: backend.setGardenVisible(window.visible && page === "garden")
    property bool closeWhenIdle: false

    component UiButton: RitmButton { appearance: window.appearance }
    component UiField: RitmTextField { appearance: window.appearance }
    component UiCombo: RitmComboBox { appearance: window.appearance }

    component NavIcon: Canvas {
        id: drawing
        required property string symbol
        property color ink: window.appearance.colors.muted
        implicitWidth: window.appearance.dp(19)
        implicitHeight: implicitWidth
        onInkChanged: requestPaint()
        onPaint: {
            const ctx = getContext("2d");
            ctx.reset();
            ctx.scale(drawing.width / 24, drawing.height / 24);
            ctx.strokeStyle = drawing.ink;
            ctx.lineWidth = 1.65;
            ctx.lineCap = "round";
            ctx.lineJoin = "round";
            ctx.beginPath();
            switch (drawing.symbol) {
            case "logo":
                ctx.moveTo(2, 13); ctx.lineTo(7, 13); ctx.lineTo(10, 5);
                ctx.lineTo(14, 19); ctx.lineTo(17, 11); ctx.lineTo(22, 11);
                break;
            case "tasks":
                ctx.roundedRect(4, 4, 16, 16, 3, 3);
                ctx.moveTo(8, 12); ctx.lineTo(11, 15); ctx.lineTo(16, 9);
                break;
            case "calendar":
                ctx.roundedRect(4, 6, 16, 14, 3, 3);
                ctx.moveTo(8, 4); ctx.lineTo(8, 8);
                ctx.moveTo(16, 4); ctx.lineTo(16, 8);
                ctx.moveTo(4, 11); ctx.lineTo(20, 11);
                break;
            case "chart":
                ctx.moveTo(5, 19); ctx.lineTo(19, 19);
                ctx.moveTo(7, 15); ctx.lineTo(7, 11);
                ctx.moveTo(12, 15); ctx.lineTo(12, 6);
                ctx.moveTo(17, 15); ctx.lineTo(17, 9);
                break;
            case "book":
                ctx.roundedRect(5, 4, 14, 16, 2, 2);
                ctx.moveTo(9, 4); ctx.lineTo(9, 20);
                ctx.moveTo(12, 9); ctx.lineTo(16, 9);
                break;
            case "garden":
                ctx.moveTo(12, 20); ctx.lineTo(12, 11);
                ctx.moveTo(12, 14); ctx.quadraticCurveTo(4, 14, 4, 6);
                ctx.quadraticCurveTo(10, 6, 12, 11);
                ctx.quadraticCurveTo(14, 4, 20, 4);
                ctx.quadraticCurveTo(20, 12, 12, 14);
                break;
            }
            ctx.stroke();
        }
    }

    component NavButton: UiButton {
        id: navButton
        property string symbol: ""
        quiet: true
        ToolTip.visible: hovered && window.topNavigation && window.narrow
        ToolTip.text: text
        Accessible.name: text
        width: window.sidebarVisible ? window.sidebarWidth - window.appearance.dp(24) : implicitWidth
        implicitHeight: window.compactLayout ? window.appearance.dp(26)
            : Math.max(implicitBackgroundHeight + topInset + bottomInset, implicitContentHeight + topPadding + bottomPadding)
        horizontalPadding: window.sidebarVisible ? window.appearance.dp(12) : 8
        contentItem: RowLayout {
            spacing: window.appearance.dp(7)
            NavIcon {
                visible: !!navButton.symbol
                symbol: navButton.symbol
                ink: navButton.highlighted ? window.appearance.colors.accent : window.appearance.colors.muted
            }
            Label {
                visible: !(window.topNavigation && window.narrow && !!navButton.symbol)
                Layout.fillWidth: true
                text: navButton.text
                font: navButton.font
                elide: Text.ElideRight
                horizontalAlignment: window.sidebarVisible ? Text.AlignLeft : Text.AlignHCenter
                color: !navButton.enabled ? window.appearance.colors.muted
                    : navButton.highlighted && window.appearance.usesSharedStyle
                        ? window.appearance.colors.accent : window.appearance.colors.text
            }
        }
    }

    property bool exiting: false
    function requestExit() {
        exiting = true;
        window.close();
    }
    onClosing: event => {
        if (window.desktop && !window.exiting && window.desktop.trayAvailable) {
            event.accepted = false;
            window.hide();
            return;
        }
        if (window.backend.busy) {
            event.accepted = false;
            window.closeWhenIdle = true;
        } else if (window.activeFocus.elapsed && !window.activeFocus.recovery) {
            event.accepted = false;
            exitFocusDialog.open();
        } else if (window.desktop) {
            window.desktop.exitNow();
        }
    }

    property var categoryOptions: [
        {
            id: "",
            title: qsTr("Все категории")
        },
        {
            id: "none",
            title: qsTr("Без категории")
        }
    ].concat(window.backend.categories)

    property bool modalOpen: [
        companionDialog, planningDialog, assistantDialog, systemDialog, regularDialog, appearanceDialog, backupDialog, restoreBackupDialog, attachmentDialog,
        exitFocusDialog, focusRecordEditor, focusEditor, taskEditor, renameEditor,
        weightEditor, deleteEditor, trashEditor, purgeEditor, attachmentPicker,
        backupFolderPicker, backupFilePicker
    ].some(dialog => dialog.visible) || pomodoroPane.dialogsOpen || gardenPane.dialogsOpen || parametersMenu.visible
    property bool shortcutsEnabled: !window.backend.busy && !window.modalOpen

    function openAppearance() {
        appearanceTheme.currentIndex = appearanceDialog.themeKeys.indexOf(window.backend.appearance.theme);
        appearanceScale.currentIndex = appearanceDialog.scales.indexOf(window.backend.appearance.scale);
        appearancePanel.currentIndex = appearanceDialog.panels.indexOf(window.backend.appearance.panel);
        appearanceDialog.attempted = false;
        appearanceDialog.open();
    }
    function scaleStep(direction) {
        const steps = [100, 125, 150];
        const index = Math.max(0, steps.indexOf(window.backend.appearance.scale));
        const next = Math.max(0, Math.min(steps.length - 1, index + direction));
        window.backend.saveAppearance(window.backend.appearance.theme, steps[next]);
    }

    component PageShortcut: Shortcut {
        required property string destination
        enabled: window.shortcutsEnabled
        onActivated: {
            window.page = destination;
            window.detailOpen = true;
        }
    }
    PageShortcut { sequence: "Ctrl+1"; destination: "tasks" }
    PageShortcut { sequence: "Ctrl+2"; destination: "calendar" }
    PageShortcut { sequence: "Ctrl+3"; destination: "statistics" }
    PageShortcut { sequence: "Ctrl+4"; destination: "materials" }
    Shortcut {
        sequences: [StandardKey.New]
        enabled: window.shortcutsEnabled
        onActivated: window.editTask({})
    }
    Shortcut {
        sequences: [StandardKey.Find]
        enabled: window.shortcutsEnabled
        onActivated: {
            window.page = "tasks";
            window.detailOpen = false;
            searchInput.forceActiveFocus();
            searchInput.selectAll();
        }
    }
    Shortcut {
        sequence: "Ctrl+,"
        enabled: window.shortcutsEnabled
        onActivated: window.openAppearance()
    }
    Shortcut {
        sequences: ["Ctrl++", "Ctrl+="]
        enabled: window.shortcutsEnabled
        onActivated: window.scaleStep(1)
    }
    Shortcut {
        sequence: "Ctrl+-"
        enabled: window.shortcutsEnabled
        onActivated: window.scaleStep(-1)
    }
    Shortcut {
        sequence: "Ctrl+0"
        enabled: window.shortcutsEnabled
        onActivated: window.backend.saveAppearance(window.backend.appearance.theme, 100)
    }

    function toggleTaskTree(identifier) {
        const position = taskList.contentY;
        window.backend.toggleExpanded(identifier);
        Qt.callLater(function () {
            taskList.contentY = Math.max(0, Math.min(position, taskList.contentHeight - taskList.height));
        });
    }
    function filterList() {
        window.backend.setFilters(searchInput.text, ["active", "completed", "all"][statusFilter.currentIndex], window.backend.categoryFilter);
    }
    function showAttachments(data) {
        attachmentDialog.taskId = window.current.id;
        attachmentDialog.nodeId = data.id;
        attachmentDialog.nodeTitle = data.title;
        attachmentDialog.attempted = false;
        attachmentDialog.choosingMaterial = false;
        attachmentDialog.open();
    }

    function askDelete(data) {
        deleteEditor.nodeId = data.id;
        deleteEditor.nodeTitle = data.title;
        deleteEditor.open();
    }
    property real savedScrollY: 0
    property string lastTaskId: ""

    component AccentButton: Button {
        id: actionButton
        horizontalPadding: window.appearance.dp(18)
        verticalPadding: window.appearance.dp(window.compactLayout ? 7 : 11)
        contentItem: Label {
            text: actionButton.text
            color: window.appearance.jungle && actionButton.enabled
                ? window.appearance.colors.text : window.appearance.colors.onAccent
            horizontalAlignment: Text.AlignHCenter
            verticalAlignment: Text.AlignVCenter
        }
        background: Rectangle {
            radius: window.appearance.controlRadius(9)
            color: {
                const colors = window.appearance.colors;
                if (!actionButton.enabled)
                    return colors.disabled;
                if (window.appearance.jungle)
                    return actionButton.down ? colors.woodDown : actionButton.hovered ? colors.woodHover : colors.wood;
                return actionButton.down ? colors.accentDown : actionButton.hovered ? colors.accentHover : colors.accentFill;
            }
            border.width: actionButton.visualFocus ? 2 : 0
            border.color: window.appearance.jungle ? window.appearance.colors.accent
                : window.appearance.usesSharedStyle ? window.appearance.colors.controlBorder : window.appearance.colors.border
            Loader {
                anchors.fill: parent
                active: window.appearance.jungle && actionButton.enabled
                sourceComponent: JungleWood {
                    uiScale: window.appearance.scale
                    hovered: actionButton.hovered
                    pressed: actionButton.down
                }
            }
        }
    }
    component TaskProgress: ProgressBar {
        id: taskProgress
        from: 0
        to: 100
        background: null
        contentItem: Item {
            implicitHeight: window.appearance.dp(6)
            Rectangle {
                anchors.fill: parent
                radius: window.appearance.dp(3)
                color: window.appearance.colors.track
            }
            Rectangle {
                width: parent.width * taskProgress.position
                height: parent.height
                radius: window.appearance.dp(3)
                color: window.appearance.colors.accent
            }
        }
    }
    component EditorDialog: RitmDialog {
        appearance: window.appearance
        padding: window.appearance.dp(window.appearance.usesSharedStyle ? 20 : 16)
        background: RitmControlBackground {
            appearance: window.appearance
            kind: "dialog"
            legacyColor: window.appearance.colors.surface
            legacyBorder: window.appearance.colors.border
            legacyBorderWidth: 1
            radius: window.appearance.dialogRadius(14)
        }
    }
    component Caption: Label {
        color: window.appearance.colors.muted
        font.pixelSize: window.appearance.dp(13)
    }

    component WeightEntry: RowLayout {
        id: weightRow
        required property var modelData
        required property int index
        property alias value: weightInput.text
        Layout.fillWidth: true
        Label {
            Layout.fillWidth: true
            textFormat: Text.PlainText
            text: weightRow.modelData.title
            wrapMode: Text.Wrap
        }
        UiField {
            id: weightInput
            objectName: "weightInput_" + weightRow.index
            Layout.preferredWidth: window.appearance.dp(85)
            text: weightRow.modelData.weight
            inputMethodHints: Qt.ImhFormattedNumbersOnly
        }
        Caption {
            text: "%"
        }
    }

    function editTask(data) {
        taskEditor.taskId = data.id || "";
        titleInput.text = data.title || "";
        descriptionInput.text = data.description || "";
        difficultyInput.text = data.difficulty || "";
        minutesInput.text = data.minutes || "";
        deadlineInput.text = data.deadline || "";
        repeatEnabled.checked = !!data.repeatDays;
        repeatInterval.text = data.repeatDays || "1";
        repeatStart.text = data.repeatStart || window.backend.calendar.today;
        formCategory.currentIndex = Math.max(0, window.backend.categories.findIndex(x => x.id === data.categoryId) + 1);
        formCategory.editText = data.category || "";
        taskEditor.open();
        titleInput.forceActiveFocus();
    }
    function applyWeights() {
        let values = {};
        for (let i = 0; i < weightFields.count; i++) {
            const row = weightFields.itemAt(i) as WeightEntry;
            values[weightEditor.rows[i].id] = row.value;
        }
        window.backend.saveWeights(values);
    }
    function renameNode(data) {
        renameEditor.nodeId = data.id;
        renameInput.text = data.title;
        renameEditor.open();
        renameInput.forceActiveFocus();
    }

    Connections {
        target: window.backend
        function onStateChanged() {
            if (window.backend.busy)
                window.savedScrollY = detailScroll.contentItem.contentY;
            else if (window.closeWhenIdle) {
                window.closeWhenIdle = false;
                Qt.callLater(window.close);
            }
            if (!window.backend.busy && taskEditor.visible && window.backend.error && !titleInput.text.trim()) {
                formScroll.contentItem.contentY = 0;
                titleInput.forceActiveFocus();
            }
        }
        function onChanged() {
            const selected = window.backend.detail.id || "";
            if (window.lastTaskId !== selected) {
                window.lastTaskId = selected;
                detailScroll.contentItem.contentY = 0;
                window.savedScrollY = 0;
            }
        }
        function onFocusChanged() {
            if (window.activeFocus.recovery && focusRecordEditor.recoveryId !== window.activeFocus.recoveryId)
                focusRecordEditor.review();
        }
        function onActionSucceeded(action: string) {
            if (action !== "save" && action !== "refresh") {
                Qt.callLater(function () {
                    const view = detailScroll.contentItem;
                    view.contentY = Math.max(0, Math.min(window.savedScrollY, view.contentHeight - view.height));
                });
            }
            if (action === "appearance")
                appearanceDialog.close();
            if (action === "inspect_backup")
                restoreBackupDialog.open();
            if (action === "restore_backup") {
                restoreBackupDialog.close();
                window.detailOpen = false;
                window.page = "tasks";
            }
            if (action === "link_material")
                attachmentDialog.choosingMaterial = false;
            if (action === "focus_exit") {
                exitFocusDialog.close();
                window.requestExit();
            }
            if (action === "focus" && focusEditor.visible)
                focusEditor.close();
            if (action === "focus_history" || (action === "focus" && !window.activeFocus.recovery))
                focusRecordEditor.close();
            if (action === "equal_weights")
                weightEditor.close();
            if (action === "save") {
                taskEditor.close();
                window.detailOpen = true;
                window.page = "tasks";
            }
            if (action === "delete")
                deleteEditor.close();
            if (action === "purge_trash") {
                purgeEditor.close();
                trashEditor.selection = [];
            }
            if (action === "rename")
                renameEditor.close();
            if (action === "weights")
                weightEditor.close();
            if (action === "add_subtask")
                newSubtask.text = "";
        }
    }

    PomodoroPane {
        id: pomodoroPane
        parent: window.inlinePomodoro ? compactPomodoroSlot : fullPomodoroSlot
        width: parent.width
        height: implicitHeight
        forceCompact: window.inlinePomodoro
        visible: window.page !== "garden"
        backend: window.backend
        appearance: window.appearance
    }

    Flow {
        id: navigation
        parent: window.sidebarVisible ? sidebarNavSlot : duskNavSlot
        width: parent.width
        spacing: window.appearance.dp(4)
        NavButton {
            objectName: "tasksPageButton"
            symbol: "tasks"
            text: qsTr("Задачи")
            highlighted: window.page === "tasks"
            onClicked: window.page = "tasks"
        }
        NavButton {
            objectName: "calendarPageButton"
            symbol: "calendar"
            text: qsTr("Календарь")
            highlighted: window.page === "calendar"
            onClicked: window.page = "calendar"
        }
        NavButton {
            objectName: "statisticsPageButton"
            symbol: "chart"
            text: qsTr("Статистика")
            highlighted: window.page === "statistics"
            onClicked: window.page = "statistics"
        }
        NavButton {
            objectName: "materialsPageButton"
            symbol: "book"
            text: qsTr("Материалы")
            highlighted: window.page === "materials"
            onClicked: window.page = "materials"
        }
        NavButton {
            objectName: "gardenButton"
            symbol: "garden"
            text: qsTr("Сад")
            enabled: !window.backend.busy
            highlighted: window.page === "garden"
            onClicked: window.page = "garden"
        }
        Rectangle {
            visible: window.sidebarVisible
            width: window.appearance.dp(160)
            height: 1
            color: window.appearance.colors.border
        }
        NavButton {
            objectName: "assistantButton"
            text: window.assistant && window.assistant.state.provider !== "mock" ? qsTr("Помощник") : qsTr("Помощник (тест)")
            visible: !!window.assistant
            enabled: !window.backend.busy
            onClicked: assistantDialog.open()
        }
        NavButton {
            objectName: "parametersButton"
            text: qsTr("Параметры")
            enabled: !window.backend.busy
            highlighted: parametersMenu.visible
            onClicked: parametersMenu.visible ? parametersMenu.close() : parametersMenu.open()
            Menu {
                id: parametersMenu
                objectName: "parametersMenu"
                focus: true
                closePolicy: Popup.CloseOnEscape | Popup.CloseOnPressOutsideParent
                onOpened: currentIndex = 0
                y: parent.height
                width: window.appearance.dp(220)
                padding: window.appearance.dp(10)
                background: RitmControlBackground {
                    appearance: window.appearance
                    kind: "dialog"
                    legacyColor: window.appearance.colors.surface
                    legacyBorder: window.appearance.colors.controlBorder
                    legacyBorderWidth: 1
                }
                MenuItem {
                    objectName: "backupsButton"
                    text: qsTr("Копии")
                    enabled: !window.backend.busy
                    onTriggered: {
                        backupDialog.attempted = false;
                        backupDialog.open();
                    }
                }
                MenuItem {
                    objectName: "systemButton"
                    visible: !!window.desktop
                    text: qsTr("Приложение")
                    enabled: !window.backend.busy
                    onTriggered: {
                        pauseOnSystem.checked = window.backend.pauseOnSystem;
                        autoStart.checked = window.desktop.settings.enabled;
                        hiddenStart.checked = window.desktop.settings.hidden;
                        systemDialog.open();
                    }
                }
                MenuItem {
                    objectName: "regularTasksButton"
                    text: qsTr("Регулярные задачи")
                    enabled: !window.backend.busy
                    onTriggered: regularDialog.open()
                }
                MenuItem {
                    objectName: "appearanceButton"
                    text: qsTr("Вид")
                    enabled: !window.backend.busy
                    onTriggered: window.openAppearance()
                }
                MenuItem {
                    objectName: "companionButton"
                    visible: !!window.companion
                    text: qsTr("Компаньон")
                    enabled: !window.backend.busy
                    onTriggered: {
                        petEnabled.checked = window.companion.state.enabled;
                        petChoice.currentIndex = companionDialog.keys.indexOf(window.companion.state.pet);
                        petSize.currentIndex = companionDialog.sizes.indexOf(window.companion.state.size);
                        petMuted.checked = window.companion.state.muted;
                        petFrequency.currentIndex = companionDialog.frequencies.indexOf(window.companion.state.frequency);
                        petBreak.value = window.companion.state.break_minutes;
                        petReducedMotion.checked = window.companion.state.reduce_motion;
                        petFullscreen.checked = window.companion.state.hide_fullscreen;
                        companionDialog.open();
                    }
                }
            }
        }
    }

    HoverHandler {
        id: skyPointer
        enabled: window.appearance.observatory && !window.appearance.reduceMotion
        blocking: false
    }
    Loader {
        parent: Overlay.overlay
        anchors.fill: parent
        z: 10000
        enabled: false
        active: window.appearance.jungle
        sourceComponent: JungleRain {
            moving: window.active && window.visible && !window.appearance.reduceMotion
        }
    }
    Loader {
        anchors.fill: parent
        anchors.leftMargin: window.sidebarWidth
        active: window.appearance.observatory
        sourceComponent: ObservatorySky {
            appearance: window.appearance
            moving: window.active && window.visible && !appearance.reduceMotion
            pointerX: skyPointer.hovered ? skyPointer.point.position.x - window.sidebarWidth : -1000
            pointerY: skyPointer.hovered ? skyPointer.point.position.y : -1000
        }
    }
    Loader {
        anchors.fill: parent
        anchors.leftMargin: window.sidebarWidth
        active: window.appearance.jungle
        sourceComponent: JungleCanopy {
            appearance: window.appearance
            moving: window.active && window.visible && !appearance.reduceMotion
        }
    }

    Rectangle {
        objectName: "workspaceSidebar"
        anchors.left: parent.left
        anchors.top: parent.top
        anchors.bottom: parent.bottom
        width: window.sidebarWidth
        visible: window.sidebarVisible
        color: window.appearance.usesSharedStyle ? window.appearance.colors.sidebar : "transparent"
        Loader {
            objectName: "jungleCornerFernLoader"
            anchors.left: parent.left
            anchors.bottom: parent.bottom
            width: parent.width
            height: Math.min(window.appearance.dp(208), sidebarFiller.height)
            active: window.appearance.jungle && window.sidebarVisible
                && height >= window.appearance.dp(92)
            sourceComponent: Item {
                clip: true
                Image {
                    objectName: "jungleCornerFern"
                    anchors.left: parent.left
                    anchors.leftMargin: -window.appearance.dp(8)
                    anchors.bottom: parent.bottom
                    anchors.bottomMargin: -window.appearance.dp(8)
                    width: parent.width
                    height: parent.height
                    horizontalAlignment: Image.AlignLeft
                    verticalAlignment: Image.AlignBottom
                    fillMode: Image.PreserveAspectFit
                    mipmap: true
                    source: "jungle/corner-fern.png"
                }
            }
        }
        Rectangle {
            anchors.right: parent.right
            height: parent.height
            width: 1
            color: window.appearance.colors.border
        }
        ColumnLayout {
            anchors.fill: parent
            anchors.margins: window.appearance.dp(12)
            spacing: window.appearance.dp(14)
            RowLayout {
                Layout.fillWidth: true
                Layout.leftMargin: window.appearance.dp(8)
                Layout.topMargin: window.appearance.dp(6)
                spacing: window.appearance.dp(10)
                Rectangle {
                    implicitWidth: window.appearance.dp(32)
                    implicitHeight: implicitWidth
                    radius: window.appearance.dp(9)
                    color: window.appearance.colors.selection
                    NavIcon {
                        anchors.centerIn: parent
                        width: implicitWidth
                        height: implicitHeight
                        symbol: "logo"
                        ink: window.appearance.colors.accent
                    }
                }
                Label {
                    text: qsTr("Ритм")
                    font.pixelSize: window.appearance.dp(19)
                    font.weight: Font.DemiBold
                }
            }
            Item {
                id: sidebarNavSlot
                Layout.fillWidth: true
                implicitHeight: navigation.implicitHeight
            }
            Item {
                id: sidebarFiller
                Layout.fillHeight: true
            }
        }
    }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: window.appearance.dp(window.compactLayout ? 12 : window.narrow ? 16 : window.appearance.dusk ? 34 : 24)
        anchors.leftMargin: window.sidebarWidth + anchors.margins
        spacing: window.appearance.dp(window.compactLayout ? 7 : window.appearance.usesSharedStyle ? 12 : 16)
        RowLayout {
            visible: window.topNavigation
            Layout.fillWidth: true
            spacing: window.appearance.dp(22)
            RowLayout {
                visible: !window.narrow
                spacing: window.appearance.dp(9)
                Rectangle {
                    implicitWidth: window.appearance.dp(30)
                    implicitHeight: implicitWidth
                    radius: window.appearance.dp(9)
                    color: window.appearance.colors.selection
                    NavIcon {
                        anchors.centerIn: parent
                        symbol: "logo"
                        ink: window.appearance.colors.accent
                    }
                }
                Label {
                    text: qsTr("Ритм")
                    font.weight: Font.DemiBold
                }
            }
            Item {
                id: duskNavSlot
                objectName: "duskNavigation"
                Layout.fillWidth: true
                implicitHeight: navigation.implicitHeight
            }
        }
        RowLayout {
            visible: window.page !== "garden" || !window.narrow
            Layout.fillWidth: true
            ColumnLayout {
                Layout.fillWidth: true
                spacing: window.appearance.dp(2)
                Label {
                    Layout.fillWidth: true
                    elide: Text.ElideRight
                    text: window.page === "tasks" ? qsTr("Мои задачи")
                        : window.page === "calendar" ? qsTr("Календарь")
                        : window.page === "statistics" ? qsTr("Статистика") : window.page === "garden" ? qsTr("Сад") : qsTr("Материалы")
                    font.pixelSize: window.appearance.dp(window.compactLayout ? 22 : window.appearance.usesSharedStyle ? 30 : 25)
                    font.weight: Font.DemiBold
                    color: window.appearance.colors.text
                }
                Caption {
                    visible: window.appearance.usesSharedStyle && window.page === "tasks" && !window.narrow
                    text: new Date().toLocaleDateString(Qt.locale("ru_RU"), "dddd, d MMMM")
                }
                Caption {
                    visible: !window.narrow && !window.appearance.usesSharedStyle
                    text: qsTr("Большая работа начинается с маленького шага")
                }
            }
            BusyIndicator {
                running: window.backend.busy
                visible: running
                implicitWidth: window.appearance.dp(30)
                implicitHeight: window.appearance.dp(30)
            }
            Item {
                id: compactPomodoroSlot
                visible: window.inlinePomodoro
                implicitWidth: visible ? pomodoroPane.implicitWidth : 0
                implicitHeight: visible ? pomodoroPane.implicitHeight : 0
            }
            AccentButton {
                objectName: "newTaskButton"
                text: qsTr("+ Задача")
                enabled: !window.backend.busy
                onClicked: window.editTask({})
            }
        }
        Caption {
            Layout.fillWidth: true
            visible: !!window.desktop && !window.desktop.trayAvailable
            wrapMode: Text.Wrap
            text: window.topNavigation && window.narrow
                ? qsTr("Трей недоступен: крестик завершает приложение.")
                : qsTr("Трей недоступен: крестик завершает приложение. Настройки запуска — в меню «Приложение».")
        }
        Rectangle {
            Layout.fillWidth: true
            implicitHeight: errorRow.implicitHeight + window.appearance.dp(20)
            radius: window.appearance.dp(10)
            color: window.appearance.colors.warningSurface
            visible: window.backend.error.length > 0 && !(window.appearance.usesSharedStyle && taskEditor.visible)
            RowLayout {
                id: errorRow
                anchors.fill: parent
                anchors.margins: window.appearance.dp(10)
                Label {
                    Layout.fillWidth: true
                    text: window.backend.error
                    wrapMode: Text.Wrap
                    color: window.appearance.colors.warning
                }
                UiButton {
                    text: qsTr("Обновить")
                    enabled: !window.backend.busy
                    onClicked: window.backend.reload()
                }
            }
        }
        Item {
            id: fullPomodoroSlot
            visible: window.page !== "garden" && !window.inlinePomodoro
            Layout.fillWidth: true
            Layout.maximumWidth: Infinity
            implicitHeight: pomodoroPane.implicitHeight
        }
        ColumnLayout {
            Layout.fillWidth: true
            visible: !!window.activeFocus.elapsed && window.page !== "garden"
            spacing: window.appearance.dp(4)
            RowLayout {
                Layout.fillWidth: true
                Label {
                    Layout.fillWidth: true
                    textFormat: Text.PlainText
                    elide: Text.ElideRight
                    text: (window.activeFocus.recovery ? qsTr("Незавершённая сессия · ")
                        : window.activeFocus.paused ? qsTr("Пауза · ") : qsTr("Фокус · "))
                        + (window.activeFocus.title || "")
                }
                Label {
                    text: (window.activeFocus.elapsed || "") + (window.activeFocus.target
                        ? " / " + window.activeFocus.target : "")
                    font.weight: Font.DemiBold
                }
                UiButton {
                    visible: !window.activeFocus.recovery
                    objectName: "focusPauseResume"
                    text: window.activeFocus.paused ? qsTr("Продолжить") : qsTr("Пауза")
                    enabled: !window.backend.busy
                    onClicked: window.backend.changeFocus(window.activeFocus.paused ? "resume" : "pause")
                }
                UiButton {
                    visible: !window.activeFocus.recovery
                    objectName: "finishFocusButton"
                    text: qsTr("Завершить")
                    enabled: !window.backend.busy
                    onClicked: window.backend.changeFocus("finish")
                }
                UiButton {
                    objectName: "reviewFocusButton"
                    visible: !!window.activeFocus.recovery
                    enabled: !window.backend.busy
                    text: qsTr("Проверить окончание")
                    onClicked: focusRecordEditor.review()
                }
            }
            RowLayout {
                Layout.fillWidth: true
                visible: !!window.activeFocus.reached
                Caption {
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    text: qsTr("Плановое время вышло. Можно завершить сессию или продолжить.")
                }
                UiButton {
                    objectName: "focusOvertimeButton"
                    text: qsTr("Продолжить сверх плана")
                    enabled: !window.backend.busy
                    onClicked: window.backend.changeFocus("overtime")
                }
            }
        }
        Rectangle {
            id: taskWeek
            objectName: "taskWeekSummary"
            readonly property var week: window.backend.statistics.currentWeek || ({})
            visible: window.appearance.usesSharedStyle && window.page === "tasks"
                && !window.narrow && window.height >= window.appearance.dp(620)
            Layout.fillWidth: true
            implicitHeight: weekRow.implicitHeight + window.appearance.dp(20)
            color: window.appearance.colors.surface
            radius: window.appearance.controlRadius(12)
            border.color: window.appearance.colors.border
            RowLayout {
                id: weekRow
                anchors.fill: parent
                anchors.margins: window.appearance.dp(12)
                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: window.appearance.dp(3)
                    Label {
                        text: qsTr("Прогресс недели")
                        font.weight: Font.DemiBold
                    }
                    Caption {
                        Layout.fillWidth: true
                        elide: Text.ElideRight
                        text: (taskWeek.week.period || "") + " · "
                            + (taskWeek.week.taskCount ? qsTr("Задач со сроком: %1").arg(taskWeek.week.taskCount)
                                : qsTr("Нет задач со сроком"))
                    }
                }
                ColumnLayout {
                    Layout.preferredWidth: window.appearance.dp(180)
                    spacing: window.appearance.dp(4)
                    visible: !!taskWeek.week.taskCount
                    Label {
                        Layout.alignment: Qt.AlignRight
                        text: (taskWeek.week.percentText || "") + "%"
                        color: window.appearance.colors.accent
                        font.weight: Font.DemiBold
                    }
                    TaskProgress {
                        Layout.fillWidth: true
                        value: taskWeek.week.percent || 0
                    }
                }
            }
        }
        GridLayout {
            Layout.fillWidth: true
            visible: window.page === "tasks" && (!window.narrow || !window.hasTask || !window.detailOpen)
            enabled: !window.backend.busy
            columns: window.appearance.usesSharedStyle && !window.narrow ? 2 : 1
            columnSpacing: window.appearance.dp(8)
            rowSpacing: window.appearance.dp(8)
            UiField {
                id: searchInput
                objectName: "searchInput"
                Layout.fillWidth: true
                placeholderText: qsTr("Поиск по названию, описанию и шагам…")
                onTextChanged: window.filterList()
            }
            RowLayout {
                Layout.fillWidth: true
                UiCombo {
                    id: statusFilter
                    objectName: "statusFilter"
                    Layout.preferredWidth: window.appearance.dp(155)
                    model: [qsTr("Активные"), qsTr("Выполненные"), qsTr("Все задачи")]
                    onActivated: window.filterList()
                }
                UiCombo {
                    id: categoryFilter
                    objectName: "categoryFilter"
                    Layout.fillWidth: true
                    textRole: "title"
                    model: window.categoryOptions
                    currentIndex: Math.max(0, window.categoryOptions.findIndex(x => x.id === window.backend.categoryFilter))
                    onActivated: index => window.backend.setFilters(searchInput.text, ["active", "completed", "all"][statusFilter.currentIndex], window.categoryOptions[index].id)
                }
                UiButton {
                    objectName: "trashButton"
                    text: qsTr("Корзина") + " (" + window.backend.trash.length + ")"
                    enabled: !window.backend.busy
                    onClicked: trashEditor.open()
                }
            }
        }
        ColumnLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            visible: window.page === "materials"
            RowLayout {
                Layout.fillWidth: true
                Caption {
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    text: qsTr("Книги и другие файлы, которые можно использовать в нескольких задачах.")
                }
                AccentButton {
                    objectName: "addMaterialButton"
                    text: qsTr("+ Материал")
                    enabled: !window.backend.busy
                    onClicked: {
                        attachmentPicker.forLibrary = true;
                        attachmentPicker.open();
                    }
                }
            }
            Pane {
                visible: window.backend.materials.length === 0
                Layout.fillWidth: true
                padding: window.appearance.usesSharedStyle ? window.appearance.dp(14) : 0
                background: Rectangle {
                    visible: window.appearance.usesSharedStyle
                    color: window.appearance.colors.surface
                    border.color: window.appearance.colors.border
                    radius: window.appearance.controlRadius(12)
                }
                contentItem: RowLayout {
                    spacing: window.appearance.dp(9)
                    NavIcon {
                        visible: window.appearance.usesSharedStyle
                        symbol: "book"
                        ink: window.appearance.colors.accent
                    }
                    Caption {
                        Layout.fillWidth: true
                        text: qsTr("Материалов пока нет")
                    }
                }
            }
            ListView {
                Layout.fillWidth: true
                Layout.fillHeight: true
                clip: true
                spacing: window.appearance.dp(6)
                model: window.backend.materials
                ScrollBar.vertical: ScrollBar {}
                delegate: Pane {
                    id: materialRow
                    required property var modelData
                    width: ListView.view.width - window.appearance.dp(12)
                    padding: window.appearance.usesSharedStyle ? window.appearance.dp(10) : 0
                    background: Rectangle {
                        visible: window.appearance.usesSharedStyle
                        color: window.appearance.colors.surface
                        radius: window.appearance.controlRadius(12)
                        border.color: window.appearance.colors.border
                    }
                    contentItem: RowLayout {
                        Label {
                            Layout.fillWidth: true
                            textFormat: Text.PlainText
                            text: materialRow.modelData.name
                            elide: Text.ElideMiddle
                        }
                        UiButton {
                            objectName: "openMaterial_" + materialRow.modelData.id
                            text: qsTr("Открыть")
                            enabled: !window.backend.busy
                            onClicked: window.backend.openAttachment(materialRow.modelData.id)
                        }
                    }
                }
            }
        }
        GardenPane {
            id: gardenPane
            objectName: "gardenPane"
            backend: window.backend
            appearance: window.appearance
            visible: window.page === "garden"
            active: window.visible && visible
            Layout.fillWidth: true
            Layout.fillHeight: true
            onLeave: window.page = "tasks"
        }
        StatisticsPane {
            appearance: window.appearance
            backend: window.backend
            visible: window.page === "statistics"
            Layout.fillWidth: true
            Layout.fillHeight: true
            onOpenTask: identifier => {
                window.backend.selectTask(identifier);
                window.detailOpen = true;
                window.page = "tasks";
            }
        }
        CalendarPane {
            planningAvailable: !!window.planner
            onOpenPlanning: {
                assistantDialog.close();
                planningDialog.open();
            }
            appearance: window.appearance
            id: calendarPane
            backend: window.backend
            visible: window.page === "calendar"
            Layout.fillWidth: true
            Layout.fillHeight: true
            onOpenTask: identifier => {
                window.backend.selectTask(identifier);
                window.detailOpen = true;
                window.page = "tasks";
            }
        }
        RowLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            visible: window.page === "tasks"
            spacing: window.appearance.dp(18)
            enabled: !window.backend.busy
            Rectangle {
                objectName: "listPanel"
                Layout.preferredWidth: window.appearance.dp(window.appearance.dusk && !window.narrow ? 680 : window.appearance.usesSharedStyle && !window.narrow ? 520 : 310)
                Layout.fillWidth: window.narrow || window.appearance.usesSharedStyle
                Layout.fillHeight: true
                visible: !window.narrow || !window.hasTask || !window.detailOpen
                color: window.appearance.usesSharedStyle ? "transparent" : window.appearance.colors.panel
                radius: window.appearance.dp(16)
                ColumnLayout {
                    anchors.fill: parent
                    anchors.margins: window.appearance.dp(window.appearance.usesSharedStyle ? 0 : 12)
                    spacing: window.appearance.dp(window.appearance.usesSharedStyle ? 8 : 12)
                    RowLayout {
                        Layout.fillWidth: true
                        Caption {
                            text: window.appearance.usesSharedStyle ? qsTr("Задачи") : qsTr("ЗАДАЧИ")
                            font.letterSpacing: window.appearance.usesSharedStyle ? 0 : 1
                        }
                        Item {
                            Layout.fillWidth: true
                        }
                        Caption {
                            text: window.backend.tasks.length
                        }
                    }
                    Label {
                        Layout.fillWidth: true
                        visible: window.backend.tasks.length === 0
                        text: qsTr("Задач не найдено.\nДобавьте задачу или измените фильтры.")
                        wrapMode: Text.Wrap
                        color: window.appearance.colors.muted
                        padding: window.appearance.dp(10)
                    }
                    ListView {
                        id: taskList
                        objectName: "taskList"
                        Layout.fillWidth: true
                        Layout.fillHeight: true
                        clip: true
                        spacing: window.appearance.dp(8)
                        model: window.backend.tasks
                        ScrollBar.vertical: ScrollBar {}
                        delegate: ItemDelegate {
                            id: taskRow
                            required property var modelData
                            required property int index
                            objectName: "taskRow_" + index
                            width: ListView.view.width
                            readonly property bool selected: modelData.id === window.current.id
                            height: taskRowContent.implicitHeight + window.appearance.dp(24)
                            onClicked: {
                                window.backend.selectTask(modelData.id);
                                window.detailOpen = true;
                            }
                            background: Rectangle {
                                radius: window.appearance.controlRadius(12)
                                color: window.appearance.usesSharedStyle
                                    ? (taskRow.selected ? window.appearance.colors.selection : taskRow.hovered
                                        ? window.appearance.colors.raised : window.appearance.dusk ? "transparent" : window.appearance.colors.surface)
                                    : taskRow.modelData.overdue ? window.appearance.colors.warningSurface
                                        : taskRow.selected ? window.appearance.colors.surface
                                        : taskRow.hovered ? window.appearance.colors.raised : "transparent"
                                border.color: taskRow.visualFocus && window.appearance.usesSharedStyle ? window.appearance.colors.accent
                                    : taskRow.selected ? window.appearance.colors.border : "transparent"
                            }
                            contentItem: ColumnLayout {
                                id: taskRowContent
                                spacing: window.appearance.dp(7)
                                Caption {
                                    visible: taskRow.modelData.firstInGroup
                                    text: taskRow.modelData.group
                                    color: taskRow.modelData.overdue ? window.appearance.colors.warning : window.appearance.colors.muted
                                    font.weight: Font.DemiBold
                                }
                                Label {
                                    Layout.fillWidth: true
                                    textFormat: Text.PlainText
                                    text: taskRow.modelData.title
                                    font.pixelSize: window.appearance.dp(16)
                                    font.weight: Font.Medium
                                    wrapMode: Text.Wrap
                                    color: window.appearance.colors.text
                                }
                                GridLayout {
                                    visible: window.appearance.usesSharedStyle
                                    Layout.fillWidth: true
                                    columns: 2
                                    columnSpacing: window.appearance.dp(10)
                                    rowSpacing: window.appearance.dp(4)
                                    Caption {
                                        Layout.fillWidth: true
                                        color: taskRow.modelData.overdue ? window.appearance.colors.warning : window.appearance.colors.muted
                                        textFormat: Text.PlainText
                                        text: (taskRow.modelData.category ? taskRow.modelData.category + " · " : "")
                                            + (taskRow.modelData.overdue ? qsTr("Просрочено · ")
                                                : taskRow.modelData.deadline ? qsTr("До ") : "")
                                            + (taskRow.modelData.repeatDays ? qsTr("Каждые %1 дн. · без просрочки").arg(taskRow.modelData.repeatDays) : taskRow.modelData.deadline || qsTr("Без дедлайна"))
                                        wrapMode: Text.Wrap
                                    }
                                    ColumnLayout {
                                        Layout.alignment: Qt.AlignRight | Qt.AlignVCenter
                                        spacing: window.appearance.dp(3)
                                        Caption {
                                            Layout.alignment: Qt.AlignRight
                                            text: taskRow.modelData.completed ? qsTr("Выполнено") : taskRow.modelData.progressText + "%"
                                            color: taskRow.selected && window.appearance.usesSharedStyle ? window.appearance.colors.accent : window.appearance.colors.muted
                                        }
                                        TaskProgress {
                                            Layout.fillWidth: true
                                            Layout.preferredWidth: window.appearance.dp(62)
                                            value: taskRow.modelData.progress
                                        }
                                    }
                                }
                                Caption {
                                    visible: !window.appearance.usesSharedStyle
                                    Layout.fillWidth: true
                                    text: (taskRow.modelData.overdue ? qsTr("Просрочено · ") : taskRow.modelData.deadline ? qsTr("До ") : "") + (taskRow.modelData.repeatDays ? qsTr("Каждые %1 дн. · без просрочки").arg(taskRow.modelData.repeatDays) : taskRow.modelData.deadline || qsTr("Без дедлайна"))
                                    wrapMode: Text.Wrap
                                }
                                Caption {
                                    visible: !window.appearance.usesSharedStyle && !!taskRow.modelData.category
                                    textFormat: Text.PlainText
                                    text: taskRow.modelData.category
                                }
                                TaskProgress {
                                    visible: !window.appearance.usesSharedStyle
                                    Layout.fillWidth: true
                                    value: taskRow.modelData.progress
                                }
                                Caption {
                                    visible: !window.appearance.usesSharedStyle
                                    text: taskRow.modelData.completed ? qsTr("Выполнено") : taskRow.modelData.progressText + qsTr("% · В работе")
                                }
                                UiButton {
                                    objectName: "expandTask_" + taskRow.index
                                    visible: taskRow.modelData.subtasks.length > 0
                                    text: taskRow.modelData.expanded ? qsTr("Скрыть шаги") : qsTr("Показать шаги")
                                    onClicked: window.toggleTaskTree(taskRow.modelData.id)
                                }
                                Repeater {
                                    model: taskRow.modelData.expanded ? taskRow.modelData.subtasks : []
                                    delegate: ColumnLayout {
                                        id: listBranch
                                        required property var modelData
                                        Layout.fillWidth: true
                                        Label {
                                            Layout.fillWidth: true
                                            textFormat: Text.PlainText
                                            text: (listBranch.modelData.completed ? "✓ " : "○ ") + listBranch.modelData.title
                                            wrapMode: Text.Wrap
                                            color: window.appearance.colors.secondary
                                        }
                                        Repeater {
                                            model: listBranch.modelData.items
                                            delegate: Label {
                                                required property var modelData
                                                Layout.fillWidth: true
                                                Layout.leftMargin: window.appearance.dp(12)
                                                textFormat: Text.PlainText
                                                text: (modelData.completed ? "✓ " : "○ ") + modelData.title
                                                wrapMode: Text.Wrap
                                                color: window.appearance.colors.muted
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
            Rectangle {
                Layout.fillWidth: true
                Layout.preferredWidth: window.appearance.usesSharedStyle ? window.appearance.dp(342) : -1
                Layout.fillHeight: true
                objectName: "detailPanel"
                visible: !window.narrow || (window.hasTask && window.detailOpen)
                color: window.appearance.colors.surface
                radius: window.appearance.controlRadius(18)
                border.color: window.appearance.usesSharedStyle ? window.appearance.colors.border : "transparent"
                Label {
                    anchors.centerIn: parent
                    width: parent.width - window.appearance.dp(40)
                    visible: !window.hasTask
                    text: qsTr("Что хочется сделать?\nСоздайте задачу, а затем разбейте её на шаги.")
                    horizontalAlignment: Text.AlignHCenter
                    wrapMode: Text.Wrap
                    color: window.appearance.colors.muted
                    font.pixelSize: window.appearance.dp(18)
                }
                ScrollView {
                    id: detailScroll
                    objectName: "detailScroll"
                    anchors.fill: parent
                    anchors.margins: window.appearance.dp(22)
                    visible: window.hasTask
                    clip: true
                    contentWidth: availableWidth
                    rightPadding: window.appearance.usesSharedStyle ? window.appearance.dp(16) : 0
                    ScrollBar.vertical.objectName: "detailScrollBar"
                    ScrollBar.vertical.palette.mid: window.appearance.colors.scrollbar ?? window.palette.mid
                    ScrollBar.vertical.palette.dark: window.appearance.colors.scrollbar ?? window.palette.dark
                    ScrollBar.horizontal.policy: ScrollBar.AlwaysOff
                    ColumnLayout {
                        width: detailScroll.availableWidth
                        spacing: window.appearance.dp(window.appearance.usesSharedStyle ? 12 : 16)
                        RowLayout {
                            Layout.fillWidth: true
                            UiButton {
                                objectName: "backToListButton"
                                visible: window.narrow
                                text: qsTr("← К списку")
                                onClicked: window.detailOpen = false
                            }
                            Caption {
                                color: window.backend.selectedOverdue ? window.appearance.colors.warning : window.appearance.colors.muted
                                text: window.appearance.usesSharedStyle
                                    ? (window.backend.selectedOverdue ? qsTr("Просрочено") : window.current.completed ? qsTr("Выполнено") : qsTr("В работе"))
                                    : (window.backend.selectedOverdue ? qsTr("ПРОСРОЧЕНО") : window.current.completed ? qsTr("ВЫПОЛНЕНО") : qsTr("В РАБОТЕ"))
                                font.letterSpacing: window.appearance.usesSharedStyle ? 0 : 1
                            }
                            Item {
                                Layout.fillWidth: true
                            }
                            UiButton {
                                objectName: "deleteTaskButton"
                                text: qsTr("Удалить")
                                onClicked: window.askDelete(window.current)
                            }
                            UiButton {
                                objectName: "editTaskButton"
                                text: qsTr("Изменить")
                                onClicked: window.editTask(window.current)
                            }
                        }
                        Caption {
                            Layout.fillWidth: true
                            visible: window.hasTask && !window.backend.tasks.some(row => row.id === window.current.id)
                            text: qsTr("Эта задача не входит в текущий фильтр списка")
                            wrapMode: Text.Wrap
                        }
                        Label {
                            Layout.fillWidth: true
                            textFormat: Text.PlainText
                            text: window.current.title || ""
                            font.pixelSize: window.appearance.dp(window.appearance.usesSharedStyle ? 22 : 27)
                            font.weight: Font.DemiBold
                            wrapMode: Text.Wrap
                            color: window.appearance.colors.text
                        }
                        UiButton {
                            objectName: "taskAttachments"
                            text: qsTr("Вложения (%1)").arg((window.backend.attachments[window.current.id] || []).length)
                            onClicked: window.showAttachments(window.current)
                        }
                        Label {
                            Layout.fillWidth: true
                            textFormat: Text.PlainText
                            text: window.current.description || qsTr("Добавьте описание в карточку задачи")
                            wrapMode: Text.Wrap
                            color: window.current.description ? window.appearance.colors.secondary : window.appearance.colors.muted
                            font.pixelSize: window.appearance.dp(15)
                        }
                        Repeater {
                            model: window.current.sourceUrls || []
                            delegate: UiButton {
                                required property string modelData
                                required property int index
                                objectName: "taskSourceLink_" + index
                                text: qsTr("Источник — письмо Gmail")
                                onClicked: Qt.openUrlExternally(modelData)
                            }
                        }
                        Flow {
                            Layout.fillWidth: true
                            spacing: window.appearance.dp(12)
                            Caption {
                                textFormat: Text.PlainText
                                visible: !!window.current.category
                                text: window.current.category || ""
                            }
                            Caption {
                                text: window.current.difficulty ? qsTr("Сложность: ") + window.current.difficulty + "/10" : qsTr("Сложность не задана")
                            }
                            Caption {
                                text: window.current.minutes ? qsTr("Ожидается: ") + window.current.minutes + qsTr(" мин") : qsTr("Время не задано")
                            }
                            Caption {
                                text: window.current.repeatDays ? qsTr("Каждые %1 дн. · %2 · без просрочки").arg(window.current.repeatDays).arg(window.current.repeatDay) : window.current.deadline ? qsTr("До ") + window.current.deadline : qsTr("Без дедлайна")
                            }
                        }
                        RowLayout {
                            Layout.fillWidth: true
                            Caption {
                                Layout.fillWidth: true
                                text: qsTr("Запланировано: ") + (window.current.plannedText || "0 мин")
                                wrapMode: Text.Wrap
                            }
                            UiButton {
                                objectName: "planTaskButton"
                                text: qsTr("+ Блок")
                                enabled: !window.current.completed
                                onClicked: {
                                    window.page = "calendar";
                                    calendarPane.beginCreate(window.current.id);
                                }
                            }
                        }
                        RowLayout {
                            Layout.fillWidth: true
                            Caption {
                                Layout.fillWidth: true
                                wrapMode: Text.Wrap
                                text: qsTr("Затрачено: ") + (window.current.focusTotal || "00:00:00")
                            }
                            UiButton {
                                objectName: "startFocusButton"
                                enabled: !window.activeFocus.recovery
                                    && ["idle", "work"].includes(window.backend.pomodoro.phase)
                                text: qsTr("Начать фокус")
                                onClicked: {
                                    focusEditor.taskId = window.current.id;
                                    focusEditor.replacing = !!window.activeFocus.elapsed;
                                    focusEditor.attempted = false;
                                    focusMinutes.text = "";
                                    focusEditor.open();
                                }
                            }
                        }
                        UiButton {
                            id: focusHistoryToggle
                            objectName: "focusHistoryButton"
                            checkable: true
                            text: qsTr("История фокуса") + " (" + (window.current.focusHistory || []).length + ")"
                        }
                        ColumnLayout {
                            Layout.fillWidth: true
                            visible: focusHistoryToggle.checked
                            UiButton {
                                objectName: "addFocusRecordButton"
                                text: qsTr("+ Запись вручную")
                                onClicked: focusRecordEditor.prepare("manual", {})
                            }
                            Caption {
                                visible: !(window.current.focusHistory || []).length
                                text: qsTr("Завершённых сессий пока нет")
                            }
                            Repeater {
                                model: focusHistoryToggle.checked ? window.current.focusHistory || [] : []
                                delegate: RowLayout {
                                    id: historyRow
                                    required property var modelData
                                    Layout.fillWidth: true
                                    Caption {
                                        Layout.fillWidth: true
                                        wrapMode: Text.Wrap
                                        text: historyRow.modelData.started + " · " + historyRow.modelData.elapsed
                                            + (historyRow.modelData.days ? "\n" + historyRow.modelData.days : "")
                                    }
                                    UiTool {
                                        objectName: "editFocusRecord_" + historyRow.modelData.id
                                        text: qsTr("Исправить")
                                        onClicked: focusRecordEditor.prepare("edit", historyRow.modelData)
                                    }
                                }
                            }
                        }
                        RowLayout {
                            Layout.fillWidth: true
                            TaskProgress {
                                Layout.fillWidth: true
                                from: 0
                                to: 100
                                value: window.current.progress || 0
                            }
                            Label {
                                text: (window.current.progressText || "0") + "%"
                                font.weight: Font.DemiBold
                                color: window.appearance.colors.accent
                            }
                        }
                        UiCheck {
                            objectName: "taskComplete"
                            text: qsTr("Задача выполнена")
                            checked: window.current.completed || false
                            nextCheckState: () => window.current.completed ? Qt.Checked : Qt.Unchecked
                            onClicked: window.backend.setCompleted(window.current.id, !window.current.completed)
                        }
                        Rectangle {
                            Layout.fillWidth: true
                            implicitHeight: window.appearance.dp(1)
                            color: window.appearance.colors.track
                        }
                        RowLayout {
                            Layout.fillWidth: true
                            Label {
                                text: qsTr("Подзадачи")
                                font.pixelSize: window.appearance.dp(19)
                                font.weight: Font.DemiBold
                                color: window.appearance.colors.text
                            }
                            Item {
                                Layout.fillWidth: true
                            }
                            UiButton {
                                objectName: "weightsButton"
                                text: qsTr("Веса")
                                enabled: window.hasTask && window.current.subtasks.length > 0
                                onClicked: {
                                    weightEditor.rows = window.current.subtasks;
                                    weightEditor.open();
                                }
                            }
                        }
                        Caption {
                            Layout.fillWidth: true
                            text: qsTr("Вес шага засчитывается, когда выполнены все его пункты.")
                            wrapMode: Text.Wrap
                        }
                        Repeater {
                            model: window.current.subtasks || []
                            delegate: Rectangle {
                                id: branch
                                required property var modelData
                                required property int index
                                Layout.fillWidth: true
                                implicitHeight: branchContent.implicitHeight + window.appearance.dp(20)
                                radius: window.appearance.dp(12)
                                color: window.appearance.colors.raised
                                ColumnLayout {
                                    id: branchContent
                                    anchors.fill: parent
                                    anchors.margins: window.appearance.dp(10)
                                    spacing: window.appearance.dp(6)
                                    RowLayout {
                                        Layout.fillWidth: true
                                        UiCheck {
                                            objectName: "branchCheck_" + branch.index
                                            checked: branch.modelData.completed
                                            nextCheckState: () => branch.modelData.completed ? Qt.Checked : Qt.Unchecked
                                            onClicked: window.backend.setCompleted(branch.modelData.id, !branch.modelData.completed)
                                        }
                                        Label {
                                            Layout.fillWidth: true
                                            textFormat: Text.PlainText
                                            text: branch.modelData.title
                                            wrapMode: Text.Wrap
                                            color: window.appearance.colors.text
                                            font.weight: Font.Medium
                                        }
                                    }
                                    Flow {
                                        Layout.fillWidth: true
                                        Layout.leftMargin: window.appearance.dp(38)
                                        spacing: window.appearance.dp(6)
                                        Caption {
                                            text: branch.modelData.weight + "%"
                                        }
                                        UiTool {
                                            text: "⋯"
                                            objectName: "renameBranch_" + branch.index
                                            Accessible.name: qsTr("Переименовать подзадачу")
                                            onClicked: window.renameNode(branch.modelData)
                                        }
                                        UiTool {
                                            objectName: "branchAttachments_" + branch.index
                                            text: qsTr("Файлы")
                                            Accessible.name: qsTr("Вложения подзадачи")
                                            onClicked: window.showAttachments(branch.modelData)
                                        }
                                        UiTool {
                                            objectName: "deleteBranch_" + branch.index
                                            text: "×"
                                            Accessible.name: qsTr("Удалить подзадачу")
                                            onClicked: window.askDelete(branch.modelData)
                                        }
                                    }
                                    Repeater {
                                        model: branch.modelData.items
                                        delegate: ColumnLayout {
                                            id: leaf
                                            required property var modelData
                                            required property int index
                                            Layout.fillWidth: true
                                            Layout.leftMargin: window.appearance.dp(23)
                                            RowLayout {
                                                Layout.fillWidth: true
                                                UiCheck {
                                                    objectName: "itemCheck_" + branch.index + "_" + leaf.index
                                                    checked: leaf.modelData.completed
                                                    nextCheckState: () => leaf.modelData.completed ? Qt.Checked : Qt.Unchecked
                                                    onClicked: window.backend.setCompleted(leaf.modelData.id, !leaf.modelData.completed)
                                                }
                                                Label {
                                                    Layout.fillWidth: true
                                                    textFormat: Text.PlainText
                                                    text: leaf.modelData.title
                                                    wrapMode: Text.Wrap
                                                    color: window.appearance.colors.secondary
                                                }
                                            }
                                            Flow {
                                                Layout.fillWidth: true
                                                Layout.leftMargin: window.appearance.dp(38)
                                                spacing: window.appearance.dp(6)
                                                UiTool {
                                                    text: "⋯"
                                                    objectName: "renameItem_" + branch.index + "_" + leaf.index
                                                    Accessible.name: qsTr("Переименовать пункт")
                                                    onClicked: window.renameNode(leaf.modelData)
                                                }
                                                UiTool {
                                                    objectName: "itemAttachments_" + branch.index + "_" + leaf.index
                                                    text: qsTr("Файлы")
                                                    Accessible.name: qsTr("Вложения пункта")
                                                    onClicked: window.showAttachments(leaf.modelData)
                                                }
                                                UiTool {
                                                    objectName: "deleteItem_" + branch.index + "_" + leaf.index
                                                    text: "×"
                                                    Accessible.name: qsTr("Удалить пункт")
                                                    onClicked: window.askDelete(leaf.modelData)
                                                }
                                            }
                                        }
                                    }
                                    RowLayout {
                                        Layout.fillWidth: true
                                        Layout.leftMargin: window.appearance.dp(23)
                                        UiField {
                                            id: newItem
                                            objectName: "newItem_" + branch.index
                                            Layout.fillWidth: true
                                            placeholderText: qsTr("Новый пункт…")
                                            onAccepted: if (text.trim())
                                                window.backend.addItem(branch.modelData.id, text)
                                        }
                                        UiButton {
                                            objectName: "addItem_" + branch.index
                                            text: "+"
                                            Accessible.name: qsTr("Добавить пункт")
                                            enabled: newItem.text.trim().length > 0
                                            onClicked: window.backend.addItem(branch.modelData.id, newItem.text)
                                        }
                                    }
                                }
                            }
                        }
                        RowLayout {
                            Layout.fillWidth: true
                            UiField {
                                id: newSubtask
                                objectName: "newSubtask"
                                Layout.fillWidth: true
                                placeholderText: qsTr("Название нового шага…")
                                onAccepted: if (text.trim())
                                    window.backend.addSubtask(text)
                            }
                            UiButton {
                                objectName: "addSubtaskButton"
                                text: qsTr("Добавить")
                                enabled: newSubtask.text.trim().length > 0
                                onClicked: window.backend.addSubtask(newSubtask.text)
                            }
                        }
                        Item {
                            implicitHeight: window.appearance.dp(10)
                        }
                    }
                }
            }
        }
        Caption {
            Layout.fillWidth: true
            visible: !window.appearance.usesSharedStyle
            text: qsTr("В своём темпе. Шаг за шагом.")
            horizontalAlignment: Text.AlignHCenter
        }
    }

    EditorDialog {
        id: regularDialog
        title: qsTr("Регулярные задачи")
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(620), window.width - 32)
        height: Math.min(window.appearance.dp(520), window.height - 32)
        modal: true
        contentItem: ScrollView {
            id: regularScroll
            contentWidth: availableWidth
            ColumnLayout {
                width: regularScroll.availableWidth
                spacing: window.appearance.dp(12)
                Caption {
                    visible: window.backend.regularTasks.length === 0
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    text: qsTr("Расписаний пока нет. При создании задачи включите «Регулярная задача».")
                }
                Repeater {
                    model: window.backend.regularTasks
                    delegate: RowLayout {
                        required property var modelData
                        Layout.fillWidth: true
                        ColumnLayout {
                            Layout.fillWidth: true
                            Label { text: modelData.title; Layout.fillWidth: true; wrapMode: Text.Wrap }
                            Caption { text: qsTr("Каждые %1 дн. · текущий повтор %2").arg(modelData.repeatDays).arg(modelData.repeatDay) }
                        }
                        UiButton {
                            objectName: "editRegularTaskButton"
                            text: qsTr("Изменить")
                            enabled: !window.backend.busy
                            onClicked: { regularDialog.close(); window.editTask(modelData); }
                        }
                    }
                }
                Caption {
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    text: qsTr("Чтобы отключить расписание, откройте «Изменить» и снимите «Регулярная задача». Текущий экземпляр станет обычной задачей.")
                }
            }
        }
        footer: UiFooter {
            UiButton { text: qsTr("Закрыть"); onClicked: regularDialog.close() }
        }
    }

    EditorDialog {
        id: appearanceDialog
        property var themeKeys: ["space", "jungle", "light", "dark", "system", "dusk"]
        property var scales: [100, 125, 150]
        property var panels: ["left", "top"]
        readonly property string selectedTheme: themeKeys[appearanceTheme.currentIndex] ?? ""
        readonly property bool themeAvailable: selectedTheme === "jungle" || selectedTheme === "space" || selectedTheme === "system" || selectedTheme === "dusk"
            || window.backend.garden.themes.indexOf(selectedTheme) >= 0
        property bool attempted: false
        title: qsTr("Оформление")
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(480), window.width - 32)
        height: Math.min(window.appearance.dp(480), window.height - 32)
        modal: true
        closePolicy: window.backend.busy ? Popup.NoAutoClose : Popup.CloseOnEscape
        contentItem: ScrollView {
            id: appearanceScroll
            contentWidth: availableWidth
            clip: true
            ColumnLayout {
                width: appearanceScroll.availableWidth
                spacing: window.appearance.dp(12)
                Caption { text: qsTr("Тема") }
                UiCombo {
                    id: appearanceTheme
                    objectName: "appearanceTheme"
                    Layout.fillWidth: true
                    model: [qsTr("Космос"), qsTr("Джунгли"), qsTr("Светлая"), qsTr("Тёмная · Графит"), qsTr("Как в системе"), qsTr("Тёмная · Сумерки")]
                }
                Caption {
                    objectName: "themeUnlockHint"
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    text: {
                        const key = appearanceDialog.selectedTheme;
                        if (appearanceDialog.themeAvailable)
                            return qsTr("Тема доступна.");
                        if (key === window.backend.appearance.theme)
                            return qsTr("Ранее выбранная тема сохранена. После смены повторный выбор потребует достижения.");
                        return qsTr("Тема открывается за достижение сада.");
                    }
                }
                Caption {
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    text: qsTr("Тема задаёт оформление, а расположение панели выбирается отдельно. В узком окне панель временно размещается сверху.")
                }
                Caption { text: qsTr("Расположение панели") }
                UiCombo {
                    id: appearancePanel
                    objectName: "appearancePanel"
                    Layout.fillWidth: true
                    model: [qsTr("Слева"), qsTr("Сверху")]
                }
                Caption { text: qsTr("Масштаб интерфейса") }
                UiCombo {
                    id: appearanceScale
                    objectName: "appearanceScale"
                    Layout.fillWidth: true
                    model: ["100%", "125%", "150%"]
                }
                Caption {
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    text: qsTr("Ctrl+N — новая задача, Ctrl+F — поиск, Ctrl+1…4 — разделы. Ctrl++/− — масштаб, Ctrl+0 — 100%. Tab — переход между элементами.")
                }
                Label {
                    Layout.fillWidth: true
                    visible: !!window.backend.appearanceError || (appearanceDialog.attempted && !!window.backend.error)
                    text: window.backend.appearanceError || window.backend.error
                    color: window.appearance.colors.warning
                    wrapMode: Text.Wrap
                }
            }
        }
        footer: UiFooter {
            UiButton {
                objectName: "cancelAppearance"
                text: qsTr("Отмена")
                enabled: !window.backend.busy
                onClicked: appearanceDialog.close()
            }
            AccentButton {
                objectName: "saveAppearance"
                text: qsTr("Применить")
                enabled: !window.backend.busy && (appearanceDialog.themeAvailable || appearanceDialog.selectedTheme === window.backend.appearance.theme)
                onClicked: {
                    appearanceDialog.attempted = true;
                    window.backend.saveAppearance(
                        appearanceDialog.themeKeys[appearanceTheme.currentIndex],
                        appearanceDialog.scales[appearanceScale.currentIndex],
                        appearanceDialog.panels[appearancePanel.currentIndex]);
                }
            }
        }
    }

    FolderDialog {
        id: backupFolderPicker
        title: qsTr("Папка резервных копий")
        onAccepted: {
            backupDialog.attempted = true;
            window.backend.setBackupFolder(selectedFolder);
        }
    }
    FileDialog {
        id: backupFilePicker
        objectName: "backupFilePicker"
        title: qsTr("Выбрать резервную копию")
        fileMode: FileDialog.OpenFile
        nameFilters: [qsTr("Архивы Ритма (*.zip)")]
        onAccepted: {
            backupDialog.attempted = true;
            window.backend.inspectBackup(selectedFile);
        }
    }

    EditorDialog {
        id: backupDialog
        property bool attempted: false
        title: qsTr("Резервные копии")
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(550), window.width - 32)
        modal: true
        closePolicy: window.backend.busy ? Popup.NoAutoClose : Popup.CloseOnEscape
        contentItem: ColumnLayout {
            Caption {
                Layout.fillWidth: true
                wrapMode: Text.Wrap
                text: qsTr("Ритм создаёт копию при первом запуске за день и хранит семь последних ежедневных копий.")
            }
            RowLayout {
                Layout.fillWidth: true
                Label {
                    Layout.fillWidth: true
                    textFormat: Text.PlainText
                    text: window.backend.backups.folder || ""
                    wrapMode: Text.WrapAnywhere
                }
                UiButton {
                    text: qsTr("Выбрать папку")
                    enabled: !window.backend.busy
                    onClicked: backupFolderPicker.open()
                }
            }
            Caption {
                Layout.fillWidth: true
                wrapMode: Text.Wrap
                visible: !!window.backend.backups.saved
                text: qsTr("Создана копия: %1").arg(window.backend.backups.saved || "")
            }
            Caption {
                Layout.fillWidth: true
                wrapMode: Text.Wrap
                visible: !!window.backend.backups.restored
                text: qsTr("Профиль восстановлен из резервной копии")
            }
            Label {
                Layout.fillWidth: true
                wrapMode: Text.Wrap
                visible: text.length > 0
                color: window.appearance.colors.warning
                text: backupDialog.attempted && window.backend.error
                    ? window.backend.error : (window.backend.backups.automaticError || "")
            }
        }
        footer: UiFooter {
            UiButton {
                objectName: "closeBackups"
                text: qsTr("Закрыть")
                enabled: !window.backend.busy
                onClicked: backupDialog.close()
            }
            UiButton {
                objectName: "chooseBackupArchive"
                text: qsTr("Восстановить…")
                enabled: !window.backend.busy
                onClicked: {
                    backupFilePicker.currentFolder = window.backend.backupFolderUrl;
                    backupFilePicker.open();
                }
            }
            AccentButton {
                objectName: "createBackupButton"
                text: qsTr("Создать копию")
                enabled: !window.backend.busy
                onClicked: {
                    backupDialog.attempted = true;
                    window.backend.createBackup();
                }
            }
        }
    }

    EditorDialog {
        id: restoreBackupDialog
        title: qsTr("Восстановить из копии?")
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(460), window.width - 32)
        modal: true
        closePolicy: window.backend.busy ? Popup.NoAutoClose : Popup.CloseOnEscape
        contentItem: ColumnLayout {
            Label {
                objectName: "backupDate"
                Layout.fillWidth: true
                wrapMode: Text.Wrap
                text: qsTr("Дата копии: %1").arg((window.backend.backups.preview || {}).dateText || "")
                font.bold: true
            }
            Caption {
                Layout.fillWidth: true
                wrapMode: Text.Wrap
                objectName: "backupScope"
                text: (window.backend.backups.preview || {}).garden
                    ? qsTr("Данные из копии заменят текущие задачи, расписание, историю фокуса, вложения, материалы и сад, включая монеты и достижения.")
                    : qsTr("Данные из копии заменят текущие задачи, расписание, историю фокуса, вложения и материалы. В этой копии сада нет.")
            }
            Caption {
                Layout.fillWidth: true
                wrapMode: Text.Wrap
                text: qsTr("После восстановления синхронизацию потребуется подключить заново. Старая очередь отправки не восстанавливается.")
            }
            Label {
                Layout.fillWidth: true
                visible: !!window.backend.error
                text: window.backend.error
                wrapMode: Text.Wrap
                color: window.appearance.colors.warning
            }
        }
        footer: UiFooter {
            UiButton {
                objectName: "cancelBackupRestore"
                text: qsTr("Отмена")
                enabled: !window.backend.busy
                onClicked: restoreBackupDialog.close()
            }
            AccentButton {
                objectName: "confirmBackupRestore"
                text: qsTr("Заменить данные")
                enabled: !window.backend.busy && !!(window.backend.backups.preview || {}).token
                onClicked: window.backend.restoreBackup()
            }
        }
    }

    FileDialog {
        id: attachmentPicker
        objectName: "attachmentPicker"
        property bool forLibrary: false
        title: forLibrary ? qsTr("Выбрать файл для материалов") : qsTr("Выбрать файл для вложения")
        fileMode: FileDialog.OpenFile
        onAccepted: {
            if (forLibrary) {
                window.backend.addMaterial(selectedFile);
            } else {
                attachmentDialog.attempted = true;
                window.backend.attachFile(attachmentDialog.taskId, attachmentDialog.nodeId, selectedFile);
            }
        }
    }

    EditorDialog {
        id: attachmentDialog
        property string taskId: ""
        property string nodeId: ""
        property string nodeTitle: ""
        property bool attempted: false
        property bool choosingMaterial: false
        property var files: window.backend.attachments[nodeId] || []
        property var availableMaterials: window.backend.materials.filter(
            material => !attachmentDialog.files.some(file => file.id === material.id)
        )
        title: qsTr("Вложения")
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(540), window.width - 32)
        height: Math.min(window.appearance.dp(400), window.height - 32)
        modal: true
        closePolicy: window.backend.busy ? Popup.NoAutoClose : Popup.CloseOnEscape
        contentItem: ColumnLayout {
            Label {
                Layout.fillWidth: true
                text: attachmentDialog.nodeTitle
                textFormat: Text.PlainText
                elide: Text.ElideRight
                font.weight: Font.DemiBold
            }
            Caption {
                visible: attachmentDialog.files.length === 0
                text: qsTr("Вложений пока нет")
            }
            ListView {
                Layout.fillWidth: true
                Layout.fillHeight: true
                clip: true
                spacing: window.appearance.dp(6)
                model: attachmentDialog.files
                ScrollBar.vertical: ScrollBar {}
                delegate: RowLayout {
                    id: attachmentRow
                    required property var modelData
                    width: ListView.view.width - window.appearance.dp(12)
                    Label {
                        Layout.fillWidth: true
                        text: attachmentRow.modelData.name
                        textFormat: Text.PlainText
                        elide: Text.ElideMiddle
                    }
                    Caption {
                        visible: attachmentRow.modelData.shared
                        text: qsTr("Из материалов")
                    }
                    UiButton {
                        objectName: "openAttachment_" + attachmentRow.modelData.id
                        text: qsTr("Открыть")
                        enabled: !window.backend.busy
                        onClicked: {
                            attachmentDialog.attempted = true;
                            window.backend.openAttachment(attachmentRow.modelData.id);
                        }
                    }
                }
            }
            Caption {
                Layout.fillWidth: true
                wrapMode: Text.Wrap
                visible: attachmentDialog.choosingMaterial && !attachmentDialog.availableMaterials.length
                text: window.backend.materials.length
                    ? qsTr("Все материалы уже прикреплены")
                    : qsTr("Сначала добавь файл во вкладке «Материалы»")
            }
            RowLayout {
                Layout.fillWidth: true
                visible: attachmentDialog.choosingMaterial && attachmentDialog.availableMaterials.length > 0
                UiCombo {
                    id: materialChoice
                    objectName: "materialChoice"
                    Layout.fillWidth: true
                    Layout.minimumWidth: 0
                    model: attachmentDialog.availableMaterials
                    textRole: "name"
                    valueRole: "id"
                }
                UiButton {
                    objectName: "linkMaterialButton"
                    text: qsTr("Прикрепить")
                    enabled: !window.backend.busy && materialChoice.currentIndex >= 0
                    onClicked: {
                        attachmentDialog.attempted = true;
                        window.backend.linkMaterial(attachmentDialog.taskId, attachmentDialog.nodeId, materialChoice.currentValue);
                    }
                }
            }
            Label {
                Layout.fillWidth: true
                visible: attachmentDialog.attempted && window.backend.error.length > 0
                text: window.backend.error
                wrapMode: Text.Wrap
                color: window.appearance.colors.warning
            }
        }
        footer: UiFooter {
            UiButton {
                objectName: "closeAttachments"
                text: qsTr("Закрыть")
                enabled: !window.backend.busy
                onClicked: attachmentDialog.close()
            }
            UiButton {
                objectName: "chooseFromMaterials"
                text: qsTr("Из материалов")
                enabled: !window.backend.busy
                onClicked: attachmentDialog.choosingMaterial = !attachmentDialog.choosingMaterial
            }
            AccentButton {
                objectName: "chooseAttachment"
                text: qsTr("+ Файл")
                enabled: !window.backend.busy
                onClicked: {
                    attachmentPicker.forLibrary = false;
                    attachmentPicker.open();
                }
            }
        }
    }

    EditorDialog {
        id: companionDialog
        visitorEnabled: true
        objectName: "companionDialog"
        property var keys: ["dragon", "cat", "dog"]
        property var sizes: [160, 224, 288, 352]
        property var frequencies: ["rare", "normal", "often"]
        title: qsTr("Компаньон")
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(520), window.width - 32)
        height: Math.min(window.appearance.dp(560), window.height - 32)
        modal: true
        contentItem: ScrollView {
            id: petScroll
            contentWidth: availableWidth
            clip: true
            rightPadding: window.appearance.usesSharedStyle ? window.appearance.dp(12) : 0
            ScrollBar.vertical.policy: window.appearance.usesSharedStyle && petForm.implicitHeight > availableHeight + 1
                ? ScrollBar.AlwaysOn : ScrollBar.AsNeeded
            ScrollBar.vertical.palette.mid: window.appearance.colors.scrollbar ?? window.palette.mid
            ScrollBar.vertical.palette.dark: window.appearance.colors.scrollbar ?? window.palette.dark
            ColumnLayout {
                id: petForm
                width: petScroll.availableWidth
                UiCheck { id: petEnabled; objectName: "petEnabled"; text: qsTr("Показывать компаньона") }
                UiCombo {
                    id: petChoice
                    objectName: "petChoice"
                    Layout.fillWidth: true
                    model: [qsTr("Китайский дракончик"), qsTr("Котёнок"), qsTr("Щенок")]
                }
                UiCombo {
                    id: petSize
                    objectName: "petSize"
                    Layout.fillWidth: true
                    model: [qsTr("Маленький"), qsTr("Средний"), qsTr("Большой"), qsTr("Очень большой")]
                }
                Caption {
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    text: qsTr("Пока используются статичные JPG. Состояние и реплики показаны под картинкой. Перетаскивание — левой кнопкой, меню — правой. Анимации подключим после готовности материалов.")
                }
                UiCheck {
                    id: petMuted
                    objectName: "petMuted"
                    text: qsTr("Отключить реплики")
                    Layout.fillWidth: true
                }
                Label { text: qsTr("Частота реплик") }
                UiCombo {
                    id: petFrequency
                    objectName: "petFrequency"
                    Layout.fillWidth: true
                    model: [qsTr("Редко — не чаще раза в 5 минут"), qsTr("Обычно — раз в 2 минуты"), qsTr("Чаще — раз в 30 секунд")]
                }
                Label { text: qsTr("Предложить перерыв после, минут") }
                UiSpin {
                    id: petBreak
                    objectName: "petBreak"
                    from: 5
                    to: 240
                    stepSize: 5
                }
                Caption {
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    text: qsTr("Считается активная работа после начала или продолжения фокуса. Пауза начинает отсчёт заново. Реплика не ставит задачу на паузу автоматически.")
                }
                UiCheck {
                    id: petReducedMotion
                    objectName: "petReducedMotion"
                    Layout.fillWidth: true
                    text: qsTr("Уменьшить анимации")
                }
                Caption {
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    text: qsTr("Настройка сохранится для будущих анимаций. Сейчас все персонажи статичны.")
                }
                UiCheck {
                    id: petFullscreen
                    objectName: "petFullscreen"
                    Layout.fillWidth: true
                    text: qsTr("Скрывать при полноэкранной работе")
                    contentItem: Label {
                        text: petFullscreen.text
                        leftPadding: petFullscreen.indicator.width + petFullscreen.spacing
                        wrapMode: Text.Wrap
                    }
                }
                Caption {
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    color: window.appearance.colors.warning
                    text: window.companion ? window.companion.state.error : ""
                }
            }
        }
        footer: UiFooter {
            UiButton {
                objectName: "applyCompanion"
                text: qsTr("Применить")
                enabled: !!window.companion && !window.companion.state.busy
                onClicked: window.companion.configure(petEnabled.checked, companionDialog.keys[petChoice.currentIndex], companionDialog.sizes[petSize.currentIndex], petMuted.checked, companionDialog.frequencies[petFrequency.currentIndex], petBreak.value, petReducedMotion.checked, petFullscreen.checked)
            }
            UiButton {
                objectName: "showCompanionAgain"
                text: qsTr("Вернуть после скрытия")
                enabled: !!window.companion && window.companion.state.enabled
                onClicked: window.companion.showAgain()
            }
            UiButton { text: qsTr("Закрыть"); objectName: "closeCompanionSettings"; onClicked: companionDialog.close() }
        }
    }

    PlanningDialog {
        id: planningDialog
        visitorEnabled: true
        planner: window.planner
        taskBackend: window.backend
        appearance: window.appearance
        parent: Overlay.overlay
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(760), parent.width - 2 * window.workspaceDialogMargin)
        height: Math.min(window.appearance.dp(680), parent.height - 2 * window.workspaceDialogMargin)
    }

    AssistantDialog {
        id: assistantDialog
        visitorEnabled: true
        connection: window.connection
        agent: window.assistant
        taskBackend: window.backend
        uiAppearance: window.appearance
        parent: Overlay.overlay
        readonly property real workspaceWidth: parent.width - window.sidebarWidth
        readonly property real offsetFromCenter: window.sidebarVisible ? window.appearance.dp(24) : 0
        x: Math.round(window.sidebarWidth + Math.max(window.workspaceDialogMargin,
            (workspaceWidth - width) / 2 - offsetFromCenter))
        y: Math.round((parent.height - height) / 2)
        width: Math.min(window.appearance.dp(760), workspaceWidth - 2 * window.workspaceDialogMargin)
        height: Math.min(window.appearance.dp(680), parent.height - 2 * window.workspaceDialogMargin)
    }

    EditorDialog {
        id: systemDialog
        objectName: "systemDialog"
        title: qsTr("Настройки приложения")
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(520), window.width - 32)
        height: Math.min(window.appearance.dp(480), window.height - 32)
        modal: true
        contentItem: ScrollView {
            id: systemScroll
            contentWidth: availableWidth
            clip: true
            rightPadding: window.appearance.usesSharedStyle ? window.appearance.dp(12) : 0
            ScrollBar.vertical.policy: window.appearance.usesSharedStyle && systemForm.implicitHeight > availableHeight + 1
                ? ScrollBar.AlwaysOn : ScrollBar.AsNeeded
            ScrollBar.vertical.palette.mid: window.appearance.colors.scrollbar ?? window.palette.mid
            ScrollBar.vertical.palette.dark: window.appearance.colors.scrollbar ?? window.palette.dark
            ColumnLayout {
                id: systemForm
                width: systemScroll.availableWidth
                Caption {
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    text: window.desktop && window.desktop.trayAvailable
                        ? qsTr("Крестик скрывает окно в трей. Фокусировка продолжает работать. Открыть окно и выйти можно через значок Ритма.")
                        : qsTr("Системный трей недоступен. Крестик завершает приложение; активную сессию потребуется подтвердить.")
                }
                UiCheck {
                    id: pauseOnSystem
                    objectName: "pauseOnSystem"
                    Layout.fillWidth: true
                    contentItem: Label {
                        text: pauseOnSystem.text
                        leftPadding: pauseOnSystem.indicator.width + pauseOnSystem.spacing
                        verticalAlignment: Text.AlignVCenter
                        wrapMode: Text.Wrap
                    }
                    text: qsTr("Приостанавливать таймер при сне и блокировке")
                    enabled: !window.backend.busy
                }
                Caption {
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    text: qsTr("По умолчанию выключено: работа вне компьютера учитывается. Фокусировка и Pomodoro продолжат отсчёт; переходы Pomodoro остаются ручными. Выключение приложения всё равно останавливает таймер.")
                }
                Caption {
                    Layout.fillWidth: true
                    visible: !!window.backend.focusSettingsError
                    text: window.backend.focusSettingsError
                    wrapMode: Text.Wrap
                    color: window.appearance.colors.warning
                }
                UiButton {
                    objectName: "saveFocusSettings"
                    text: qsTr("Применить настройку таймера")
                    enabled: !window.backend.busy
                    onClicked: window.backend.saveFocusSettings(pauseOnSystem.checked)
                }
                UiCheck {
                    id: autoStart
                    objectName: "autoStart"
                    text: qsTr("Запускать при входе в систему")
                    enabled: !!window.desktop && window.desktop.settings.supported && !window.desktop.settings.busy
                }
                UiCheck {
                    id: hiddenStart
                    objectName: "hiddenStart"
                    text: qsTr("Запускать скрытым в трей")
                    enabled: autoStart.enabled && autoStart.checked
                }
                Caption {
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    text: qsTr("Без доступного трея окно всегда показывается. Для персонажа есть отдельная кнопка «Компаньон».")
                }
                Caption {
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    text: window.desktop ? window.desktop.settings.error : ""
                    color: window.appearance.colors.warning
                }
            }
        }
        footer: UiFooter {
            UiButton {
                objectName: "saveAutostart"
                text: qsTr("Применить автозапуск")
                enabled: autoStart.enabled
                onClicked: window.desktop.save(autoStart.checked, hiddenStart.checked)
            }
            UiButton {
                objectName: "exitApplication"
                text: qsTr("Выйти из приложения")
                onClicked: {
                    systemDialog.close();
                    window.requestExit();
                }
            }
            UiButton {
                objectName: "closeSystemDialog"
                text: qsTr("Закрыть настройки")
                onClicked: systemDialog.close()
            }
        }
    }

    EditorDialog {
        id: exitFocusDialog
        objectName: "exitFocusDialog"
        onClosed: if (!window.backend.busy) window.exiting = false
        title: qsTr("Завершить фокус и выйти?")
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(460), window.width - 32)
        modal: true
        closePolicy: window.backend.busy ? Popup.NoAutoClose : Popup.CloseOnEscape
        contentItem: ColumnLayout {
            Caption {
                Layout.fillWidth: true
                wrapMode: Text.Wrap
                text: qsTr("Текущее рабочее время сохранится в истории задачи.")
            }
            Label {
                Layout.fillWidth: true
                visible: window.backend.error.length > 0
                wrapMode: Text.Wrap
                text: window.backend.error
                color: window.appearance.colors.warning
            }
        }
        footer: UiFooter {
            UiButton {
                objectName: "cancelFocusExit"
                text: qsTr("Остаться")
                enabled: !window.backend.busy
                onClicked: { window.exiting = false; exitFocusDialog.close(); }
            }
            AccentButton {
                objectName: "confirmFocusExit"
                text: qsTr("Завершить и выйти")
                enabled: !window.backend.busy
                onClicked: window.backend.finishFocusForExit()
            }
        }
    }

    EditorDialog {
        id: focusRecordEditor
        property string mode: "manual"
        property string taskId: ""
        property string recordId: ""
        property string recoveryId: ""
        property int revision: 0
        property bool attempted: false
        title: mode === "recover" ? qsTr("Проверить окончание сессии")
            : mode === "edit" ? qsTr("Исправить длительность") : qsTr("Запись времени вручную")
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(540), window.width - 32)
        modal: true
        closePolicy: window.backend.busy ? Popup.NoAutoClose : Popup.CloseOnEscape

        function prepare(kind, entry) {
            mode = kind;
            taskId = window.current.id || "";
            recordId = entry.id || "";
            revision = entry.revision || 0;
            recordStart.text = "";
            recordEnd.text = "";
            recordDuration.text = entry.durationInput || "";
            attempted = false;
            open();
        }
        function review() {
            recoveryId = window.activeFocus.recoveryId;
            prepare("recover", {});
        }
        contentItem: ColumnLayout {
            spacing: window.appearance.dp(8)
            Caption {
                Layout.fillWidth: true
                wrapMode: Text.Wrap
                text: focusRecordEditor.mode === "edit"
                    ? qsTr("При сокращении убирается время с конца записи. При увеличении продлевается последний рабочий интервал.")
                    : focusRecordEditor.mode === "recover"
                        ? (window.activeFocus.lastStart
                            ? qsTr("Последний рабочий интервал начался: ") + window.activeFocus.lastStart
                            : qsTr("Сессия была на паузе. Уже записанное рабочее время сохранится."))
                        : qsTr("Укажи начало и окончание в местном времени.")
            }
            DateTimeField {
                appearance: window.appearance
                allowOffset: true
                id: recordStart
                objectName: "focusRecordStart"
                visible: focusRecordEditor.mode === "manual"
                Layout.fillWidth: true
                placeholderText: qsTr("Начало · ДД.ММ.ГГГГ ЧЧ:ММ")
            }
            DateTimeField {
                appearance: window.appearance
                allowOffset: true
                id: recordEnd
                objectName: "focusRecordEnd"
                visible: focusRecordEditor.mode !== "edit"
                Layout.fillWidth: true
                placeholderText: qsTr("Окончание · ДД.ММ.ГГГГ ЧЧ:ММ")
            }
            UiField {
                id: recordDuration
                objectName: "focusRecordDuration"
                visible: focusRecordEditor.mode === "edit"
                Layout.fillWidth: true
                placeholderText: qsTr("Длительность · ЧЧ:ММ:СС")
            }
            UiButton {
                objectName: "recoverKnownFocusButton"
                visible: focusRecordEditor.mode === "recover"
                enabled: !window.backend.busy
                text: qsTr("Завершить по последней отметке")
                onClicked: {
                    focusRecordEditor.attempted = true;
                    window.backend.recoverFocus(focusRecordEditor.recoveryId, "", true);
                }
            }
            Label {
                Layout.fillWidth: true
                visible: focusRecordEditor.attempted && window.backend.error.length > 0
                wrapMode: Text.Wrap
                text: window.backend.error
                color: window.appearance.colors.warning
            }
        }
        footer: UiFooter {
            UiButton {
                text: focusRecordEditor.mode === "recover" ? qsTr("Позже") : qsTr("Отмена")
                enabled: !window.backend.busy
                onClicked: focusRecordEditor.close()
            }
            AccentButton {
                objectName: "saveFocusRecordButton"
                text: qsTr("Сохранить")
                enabled: !window.backend.busy
                onClicked: {
                    focusRecordEditor.attempted = true;
                    if (focusRecordEditor.mode === "recover")
                        window.backend.recoverFocus(focusRecordEditor.recoveryId, recordEnd.text, false);
                    else if (focusRecordEditor.mode === "manual")
                        window.backend.addFocusRecord(focusRecordEditor.taskId, recordStart.text, recordEnd.text);
                    else
                        window.backend.editFocusRecord(focusRecordEditor.recordId, focusRecordEditor.revision, recordDuration.text);
                }
            }
        }
    }

    EditorDialog {
        id: focusEditor
        property string taskId: ""
        property bool replacing: false
        property bool attempted: false
        title: qsTr("Начать фокус-сессию")
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(460), window.width - 32)
        modal: true
        closePolicy: window.backend.busy ? Popup.NoAutoClose : Popup.CloseOnEscape
        contentItem: ColumnLayout {
            Caption {
                Layout.fillWidth: true
                wrapMode: Text.Wrap
                text: window.backend.pomodoro.active
                    ? qsTr("Цикл Pomodoro продолжится на выбранной задаче.")
                    : qsTr("Оставь поле пустым для секундомера или укажи плановую длительность.")
            }
            UiField {
                id: focusMinutes
                objectName: "focusMinutesInput"
                enabled: !window.backend.pomodoro.active
                Layout.fillWidth: true
                placeholderText: qsTr("Плановая длительность, мин")
                inputMethodHints: Qt.ImhDigitsOnly
            }
            Caption {
                Layout.fillWidth: true
                visible: focusEditor.replacing
                wrapMode: Text.Wrap
                text: qsTr("Текущая сессия завершится и сохранится в истории.")
            }
            Label {
                Layout.fillWidth: true
                visible: focusEditor.attempted && window.backend.error.length > 0
                wrapMode: Text.Wrap
                text: window.backend.error
                color: window.appearance.colors.warning
            }
        }
        footer: UiFooter {
            UiButton {
                text: qsTr("Отмена")
                enabled: !window.backend.busy
                onClicked: focusEditor.close()
            }
            AccentButton {
                objectName: "confirmFocusButton"
                enabled: !window.backend.busy
                text: focusEditor.replacing ? qsTr("Завершить текущую и начать") : qsTr("Начать")
                onClicked: {
                    focusEditor.attempted = true;
                    window.backend.startFocus(focusEditor.taskId, focusMinutes.text, focusEditor.replacing);
                }
            }
        }
    }

    EditorDialog {
        id: taskEditor
        property string taskId: ""
        title: taskId ? qsTr("Изменить задачу") : qsTr("Новая задача")
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(550), window.width - 32)
        height: Math.min(window.appearance.dp(window.appearance.usesSharedStyle ? 595 : 680), window.height - 32)
        modal: true
        closePolicy: window.backend.busy ? Popup.NoAutoClose : Popup.CloseOnEscape
        contentItem: ScrollView {
            id: formScroll
            contentWidth: availableWidth
            clip: true
            ColumnLayout {
                width: formScroll.availableWidth
                spacing: window.appearance.dp(12)
                enabled: !window.backend.busy
                Caption {
                    text: qsTr("Название *")
                }
                UiField {
                    id: titleInput
                    objectName: "titleInput"
                    invalid: !!window.backend.error && !text.trim()
                    Layout.fillWidth: true
                    placeholderText: qsTr("Например, лабораторная по физике")
                }
                Label {
                    Layout.fillWidth: true
                    visible: window.appearance.usesSharedStyle && window.backend.error.length > 0
                    text: window.backend.error
                    color: window.appearance.colors.warning
                    wrapMode: Text.Wrap
                }
                Caption {
                    text: qsTr("Категория · выберите или введите новую")
                }
                UiCombo {
                    id: formCategory
                    objectName: "formCategory"
                    Layout.fillWidth: true
                    editable: true
                    textRole: "title"
                    model: [
                        {
                            id: "",
                            title: ""
                        }
                    ].concat(window.backend.categories)
                }
                Caption {
                    text: qsTr("Описание")
                }
                TextArea {
                    id: descriptionInput
                    objectName: "descriptionInput"
                    Layout.fillWidth: true
                    Layout.preferredHeight: window.appearance.dp(95)
                    wrapMode: TextEdit.Wrap
                    background: Rectangle {
                        color: window.appearance.usesSharedStyle ? window.appearance.colors.field : window.appearance.colors.raised
                        radius: window.appearance.controlRadius(6)
                        border.width: window.appearance.usesSharedStyle ? (descriptionInput.activeFocus ? 2 : 1) : 0
                        border.color: window.appearance.usesSharedStyle && descriptionInput.activeFocus
                            ? window.appearance.colors.accent
                            : window.appearance.usesSharedStyle ? window.appearance.colors.controlBorder : "transparent"
                    }
                }
                RowLayout {
                    Layout.fillWidth: true
                    ColumnLayout {
                        Layout.fillWidth: true
                        Caption {
                            text: qsTr("Сложность · 1–10")
                        }
                        UiField {
                            id: difficultyInput
                            objectName: "difficultyInput"
                            Layout.fillWidth: true
                            placeholderText: qsTr("Не задана")
                            inputMethodHints: Qt.ImhDigitsOnly
                        }
                    }
                    ColumnLayout {
                        Layout.fillWidth: true
                        Caption {
                            text: qsTr("Время · минуты")
                        }
                        UiField {
                            id: minutesInput
                            objectName: "minutesInput"
                            Layout.fillWidth: true
                            placeholderText: qsTr("Не задано")
                            inputMethodHints: Qt.ImhFormattedNumbersOnly
                        }
                    }
                }
                UiCheck {
                    id: repeatEnabled
                    objectName: "repeatEnabled"
                    text: qsTr("Регулярная задача")
                    onToggled: if (checked) deadlineInput.text = ""
                }
                RowLayout {
                    visible: repeatEnabled.checked
                    Layout.fillWidth: true
                    ColumnLayout {
                        Layout.fillWidth: true
                        Caption { text: qsTr("Каждые N дней") }
                        UiField {
                            id: repeatInterval
                            objectName: "repeatInterval"
                            Layout.fillWidth: true
                            inputMethodHints: Qt.ImhDigitsOnly
                        }
                    }
                    ColumnLayout {
                        Layout.fillWidth: true
                        Caption { text: qsTr("Первый день · ГГГГ-ММ-ДД") }
                        UiField {
                            id: repeatStart
                            objectName: "repeatStart"
                            Layout.fillWidth: true
                            placeholderText: "2026-11-26"
                        }
                    }
                }
                Caption {
                    visible: repeatEnabled.checked
                    Layout.fillWidth: true
                    wrapMode: Text.Wrap
                    text: qsTr("Повтор по расписанию, без просрочки. Следующий заменяет пропущенный. Новому повтору передаются текст и подзадачи; файлы, календарные блоки и фокус остаются у прежнего.")
                }
                Caption {
                    visible: !repeatEnabled.checked
                    text: qsTr("Дедлайн · местное время")
                }
                DateTimeField {
                    appearance: window.appearance
                    allowEmpty: true
                    id: deadlineInput
                    visible: !repeatEnabled.checked
                    objectName: "deadlineInput"
                    Layout.fillWidth: true
                    placeholderText: "ДД.ММ.ГГГГ ЧЧ:ММ"
                }
                Caption {
                    Layout.fillWidth: true
                    text: qsTr("Оставьте поле пустым, если срока нет. Обязательно только название.")
                    wrapMode: Text.Wrap
                }
                Label {
                    Layout.fillWidth: true
                    visible: !window.appearance.usesSharedStyle && window.backend.error.length > 0
                    text: window.backend.error
                    color: window.appearance.colors.warning
                    wrapMode: Text.Wrap
                }
            }
        }
        footer: UiFooter {
            UiButton {
                text: qsTr("Отмена")
                enabled: !window.backend.busy
                onClicked: taskEditor.close()
            }
            AccentButton {
                objectName: "saveTaskButton"
                text: qsTr("Сохранить")
                enabled: !window.backend.busy
                onClicked: window.backend.saveTask(taskEditor.taskId, {
                    title: titleInput.text,
                    description: descriptionInput.text,
                    difficulty: difficultyInput.text,
                    minutes: minutesInput.text,
                    deadline: repeatEnabled.checked ? "" : deadlineInput.text,
                    repeatDays: repeatEnabled.checked ? repeatInterval.text : "",
                    repeatStart: repeatStart.text,
                    category: formCategory.editText,
                    categoryId: formCategory.currentIndex > 0 ? window.backend.categories[formCategory.currentIndex - 1].id : ""
                })
            }
        }
    }
    EditorDialog {
        id: renameEditor
        property string nodeId: ""
        title: qsTr("Название пункта")
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(460), window.width - 40)
        modal: true
        closePolicy: window.backend.busy ? Popup.NoAutoClose : Popup.CloseOnEscape
        contentItem: ColumnLayout {
            UiField {
                id: renameInput
                objectName: "renameInput"
                Layout.fillWidth: true
                enabled: !window.backend.busy
            }
            Label {
                Layout.fillWidth: true
                visible: window.backend.error.length > 0
                text: window.backend.error
                color: window.appearance.colors.warning
                wrapMode: Text.Wrap
            }
        }
        footer: UiFooter {
            UiButton {
                text: qsTr("Отмена")
                enabled: !window.backend.busy
                onClicked: renameEditor.close()
            }
            AccentButton {
                objectName: "saveRenameButton"
                text: qsTr("Сохранить")
                enabled: !window.backend.busy
                onClicked: window.backend.renameNode(renameEditor.nodeId, renameInput.text)
            }
        }
    }
    EditorDialog {
        id: weightEditor
        property var rows: []
        title: qsTr("Вес подзадач")
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(490), window.width - 40)
        height: Math.min(window.appearance.dp(520), window.height - 40)
        modal: true
        closePolicy: window.backend.busy ? Popup.NoAutoClose : Popup.CloseOnEscape
        contentItem: ScrollView {
            id: weightScroll
            contentWidth: availableWidth
            clip: true
            ColumnLayout {
                width: weightScroll.availableWidth
                spacing: window.appearance.dp(12)
                enabled: !window.backend.busy
                Caption {
                    Layout.fillWidth: true
                    text: qsTr("Укажите доли с точностью до 0,01%. Сумма — 100%.")
                    wrapMode: Text.Wrap
                }
                Repeater {
                    id: weightFields
                    model: weightEditor.rows
                    delegate: WeightEntry {}
                }
                Caption {
                    Layout.fillWidth: true
                    text: qsTr("Пункт с нулевым весом тоже нужно выполнить, чтобы завершить задачу.")
                    wrapMode: Text.Wrap
                }
                Label {
                    Layout.fillWidth: true
                    visible: window.backend.error.length > 0
                    text: window.backend.error
                    color: window.appearance.colors.warning
                    wrapMode: Text.Wrap
                }
                UiButton {
                    text: qsTr("Распределить поровну")
                    onClicked: window.backend.equalWeights()
                }
            }
        }
        footer: UiFooter {
            UiButton {
                text: qsTr("Отмена")
                enabled: !window.backend.busy
                onClicked: weightEditor.close()
            }
            AccentButton {
                objectName: "saveWeightsButton"
                text: qsTr("Сохранить")
                enabled: !window.backend.busy
                onClicked: window.applyWeights()
            }
        }
    }
    EditorDialog {
        id: deleteEditor
        property string nodeId: ""
        property string nodeTitle: ""
        title: qsTr("Переместить в корзину?")
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(460), window.width - 32)
        modal: true
        closePolicy: window.backend.busy ? Popup.NoAutoClose : Popup.CloseOnEscape
        contentItem: ColumnLayout {
            Label {
                Layout.fillWidth: true
                textFormat: Text.PlainText
                text: deleteEditor.nodeTitle
                wrapMode: Text.Wrap
                font.bold: true
            }
            Caption {
                Layout.fillWidth: true
                text: qsTr("Пункт и его вложенные шаги исчезнут из списка. Их можно будет восстановить из корзины.")
                wrapMode: Text.Wrap
            }
            Label {
                Layout.fillWidth: true
                visible: !!window.backend.error
                text: window.backend.error
                color: window.appearance.colors.warning
                wrapMode: Text.Wrap
            }
        }
        footer: UiFooter {
            UiButton {
                objectName: "cancelDeleteButton"
                text: qsTr("Отмена")
                enabled: !window.backend.busy
                onClicked: deleteEditor.close()
            }
            AccentButton {
                objectName: "confirmDeleteButton"
                text: qsTr("В корзину")
                enabled: !window.backend.busy
                onClicked: window.backend.deleteNode(deleteEditor.nodeId)
            }
        }
    }
    EditorDialog {
        id: trashEditor
        property var selection: []
        property var selectedRows: window.backend.trash.filter(row => trashEditor.selection.includes(row.id))
        onOpened: selection = []
        title: qsTr("Корзина")
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(600), window.width - 32)
        height: Math.min(window.appearance.dp(560), window.height - 32)
        modal: true
        closePolicy: window.backend.busy ? Popup.NoAutoClose : Popup.CloseOnEscape
        contentItem: ScrollView {
            id: trashScroll
            contentWidth: availableWidth
            clip: true
            ColumnLayout {
                width: trashScroll.availableWidth
                spacing: window.appearance.dp(12)
                Caption {
                    Layout.fillWidth: true
                    text: qsTr("Восстановите родительскую задачу перед её отдельно удалёнными пунктами. Если состав или веса менялись, восстановленный шаг получит новую долю.")
                    wrapMode: Text.Wrap
                }
                Label {
                    visible: window.backend.trash.length === 0
                    text: qsTr("Корзина пуста")
                }
                Caption {
                    Layout.fillWidth: true
                    visible: window.backend.pendingCleanup > 0
                    wrapMode: Text.Wrap
                    text: qsTr("Осталось удалить копий файлов: %1. Повтори очистку, когда файлы будут доступны.")
                        .arg(window.backend.pendingCleanup)
                }
                UiButton {
                    visible: window.backend.pendingCleanup > 0
                    enabled: !window.backend.busy
                    text: qsTr("Повторить очистку файлов")
                    onClicked: window.backend.reload()
                }
                Repeater {
                    model: window.backend.trash
                    delegate: RowLayout {
                        id: trashRow
                        required property var modelData
                        required property int index
                        Layout.fillWidth: true
                        UiCheck {
                            objectName: "selectTrash_" + trashRow.index
                            Accessible.name: qsTr("Выбрать: %1").arg(trashRow.modelData.title)
                            checked: trashEditor.selection.includes(trashRow.modelData.id)
                            enabled: !window.backend.busy
                            nextCheckState: () => checked ? Qt.Unchecked : Qt.Checked
                            onClicked: {
                                const id = trashRow.modelData.id;
                                if (trashEditor.selection.includes(id))
                                    trashEditor.selection = trashEditor.selection.filter(value => value !== id);
                                else
                                    trashEditor.selection = trashEditor.selection.concat([id]);
                            }
                        }
                        ColumnLayout {
                            Layout.fillWidth: true
                            Label {
                                Layout.fillWidth: true
                                textFormat: Text.PlainText
                                text: trashRow.modelData.title
                                wrapMode: Text.Wrap
                            }
                            Caption {
                                text: [qsTr("Задача"), qsTr("Подзадача"), qsTr("Пункт")][trashRow.modelData.kind] + " · " + trashRow.modelData.deletedText
                            }
                        }
                        UiButton {
                            objectName: "restore_" + trashRow.index
                            text: qsTr("Восстановить")
                            enabled: !window.backend.busy
                            onClicked: window.backend.restoreEntry(trashRow.modelData.id)
                        }
                    }
                }
                Label {
                    Layout.fillWidth: true
                    visible: !!window.backend.error
                    text: window.backend.error
                    color: window.appearance.colors.warning
                    wrapMode: Text.Wrap
                }
            }
        }
        footer: UiFooter {
            UiButton {
                objectName: "closeTrashButton"
                text: qsTr("Закрыть")
                enabled: !window.backend.busy
                onClicked: trashEditor.close()
            }
            UiButton {
                objectName: "purgeSelectedButton"
                text: qsTr("Удалить выбранное (%1)").arg(trashEditor.selectedRows.length)
                enabled: !window.backend.busy && trashEditor.selectedRows.length > 0
                onClicked: {
                    purgeEditor.entries = trashEditor.selectedRows;
                    purgeEditor.attempted = false;
                    purgeEditor.open();
                }
            }
        }
    }
    EditorDialog {
        id: purgeEditor
        property var entries: []
        property bool attempted: false
        title: qsTr("Удалить без восстановления?")
        anchors.centerIn: parent
        width: Math.min(window.appearance.dp(500), window.width - 32)
        height: Math.min(window.appearance.dp(370), window.height - 32)
        modal: true
        closePolicy: window.backend.busy ? Popup.NoAutoClose : Popup.CloseOnEscape
        contentItem: ColumnLayout {
            Caption {
                Layout.fillWidth: true
                wrapMode: Text.Wrap
                text: qsTr("Выбранные записи и их связанные данные будут удалены. Исходные файлы и общая библиотека сохранятся.")
            }
            ListView {
                Layout.fillWidth: true
                Layout.fillHeight: true
                clip: true
                model: purgeEditor.entries
                delegate: Label {
                    required property var modelData
                    width: ListView.view.width
                    text: modelData.title
                    textFormat: Text.PlainText
                    elide: Text.ElideRight
                }
            }
            Label {
                Layout.fillWidth: true
                visible: purgeEditor.attempted && !!window.backend.error
                text: window.backend.error
                color: window.appearance.colors.warning
                wrapMode: Text.Wrap
            }
        }
        footer: UiFooter {
            UiButton {
                objectName: "cancelPurgeButton"
                text: qsTr("Отмена")
                enabled: !window.backend.busy
                onClicked: purgeEditor.close()
            }
            AccentButton {
                objectName: "confirmPurgeButton"
                text: qsTr("Удалить навсегда")
                enabled: !window.backend.busy
                onClicked: {
                    purgeEditor.attempted = true;
                    window.backend.purgeTrash(purgeEditor.entries.map(entry => entry.id));
                }
            }
        }
    }

}
