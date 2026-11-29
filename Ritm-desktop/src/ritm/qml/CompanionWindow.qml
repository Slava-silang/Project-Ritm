import QtQuick

Window {
    id: petWindow
    required property var companion
    readonly property bool imageReady: petImage.status === Image.Ready
    title: qsTr("Ритм — компаньон")
    objectName: "companionWindow"
    visible: false
    color: "transparent"
    flags: Qt.Tool | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.WindowDoesNotAcceptFocus
    width: companion.state.size
    height: width + 100
    Image {
        id: petImage
        objectName: "companionImage"
        x: 16
        y: 116 + petWindow.companion.frameOffset
        width: parent.width - 32
        height: width
        source: petWindow.companion.frameImage
        fillMode: Image.PreserveAspectFit
        asynchronous: false
        smooth: false
    }
    Rectangle {
        id: speechBubble
        objectName: "companionSpeechBubble"
        visible: petWindow.companion.state.phrase.length > 0
        x: 8
        y: 8
        width: parent.width - 16
        height: 80
        radius: 12
        color: "#fff9e9"
        border.color: "#806d4b"
        Rectangle {
            anchors.horizontalCenter: parent.horizontalCenter
            y: parent.height - 6
            width: 12
            height: 12
            rotation: 45
            color: speechBubble.color
            z: -1
        }
        Text {
            objectName: "companionSpeechText"
            anchors.fill: parent
            anchors.margins: 10
            text: petWindow.companion.state.phrase
            textFormat: Text.PlainText
            wrapMode: Text.Wrap
            color: "#302d26"
            font.pixelSize: petWindow.width < 200 ? 10 : 12
            horizontalAlignment: Text.AlignHCenter
            verticalAlignment: Text.AlignVCenter
        }
    }
}
