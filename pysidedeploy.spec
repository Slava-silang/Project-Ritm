[app]
title = ritm
project_dir = .
input_file = src/main.py
exec_directory = dist
project_file =
icon =

[python]
packages = Nuitka,ordered-set,zstandard

[qt]
qml_files = src/ritm/qml/Appearance.qml,src/ritm/qml/AssistantDialog.qml,src/ritm/qml/CalendarPane.qml,src/ritm/qml/CompanionWindow.qml,src/ritm/qml/ConnectionPane.qml,src/ritm/qml/CopilotPane.qml,src/ritm/qml/DateTimeField.qml,src/ritm/qml/DayTimeline.qml,src/ritm/qml/DialogVisitor.qml,src/ritm/qml/GardenPane.qml,src/ritm/qml/GardenProgress.qml,src/ritm/qml/GmailPane.qml,src/ritm/qml/JungleCanopy.qml,src/ritm/qml/JungleRain.qml,src/ritm/qml/JungleWood.qml,src/ritm/qml/LocalModelPane.qml,src/ritm/qml/MailProposalPane.qml,src/ritm/qml/Main.qml,src/ritm/qml/MediaDialog.qml,src/ritm/qml/ObservatorySky.qml,src/ritm/qml/PlanningDialog.qml,src/ritm/qml/PomodoroPane.qml,src/ritm/qml/RitmButton.qml,src/ritm/qml/RitmCheckBox.qml,src/ritm/qml/RitmComboBox.qml,src/ritm/qml/RitmControlBackground.qml,src/ritm/qml/RitmDialog.qml,src/ritm/qml/RitmDialogFooter.qml,src/ritm/qml/RitmScrollView.qml,src/ritm/qml/RitmSpinBox.qml,src/ritm/qml/RitmTextArea.qml,src/ritm/qml/RitmTextField.qml,src/ritm/qml/SkillPane.qml,src/ritm/qml/StatisticsPane.qml
excluded_qml_plugins =
modules = Core,Gui,Widgets,DBus,Network,Qml,Quick,QuickControls2
plugins = platforms,imageformats,tls,platforminputcontexts

[nuitka]
mode = standalone
extra_args = --noinclude-qt-translations --output-filename=ritm.bin --static-libpython=no --jobs=4 --disable-ccache --report=build/compilation-report.xml
macos.permissions =
