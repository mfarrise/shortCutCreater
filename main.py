import os
import sys

from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton, QWidget, QVBoxLayout, QLineEdit, QCheckBox, \
    QFileDialog

from WindowPositionManipulations import center_window

#
class Main_Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.app_path=None
        self.icon_path=None
        self.central_widget = QWidget()
        self.layout = QVBoxLayout()
        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.layout)

        self.app_button=QPushButton("pick app")
        self.app_button.clicked.connect(self.pick_app_path)

        self.icon_button=QPushButton("pick icon")
        self.icon_button.clicked.connect(self.pick_icon_path)
        self.name_line_edit = QLineEdit()
        self.name_line_edit.setPlaceholderText("Name")

        self.console_check=QCheckBox("Console")
        self.console_check.setChecked(False)

        self.create_button = QPushButton("create")
        self.create_button.clicked.connect(self.create_shortcut)

        self.layout.addWidget(self.app_button)
        self.layout.addWidget(self.icon_button)
        self.layout.addWidget(self.name_line_edit)
        self.layout.addWidget(self.console_check)
        self.layout.addWidget(self.create_button)
        self.setFixedSize(600,200)
        center_window(self)


    def pick_app_path(self):
        self.app_path = self.return_path()
        self.app_button.setText(str(self.app_path))
    def pick_icon_path(self):
        self.icon_path = self.return_path()
        self.icon_button.setText(str(self.icon_path))
    def return_path(self):
        file_path, _ = QFileDialog.getOpenFileName(
            window,
            "Select a file",
            os.path.expanduser("~"),  # starting directory
            "All Files (*);;Text Files (*.txt)"
        )

        if file_path:
            return file_path

    def create_shortcut(self):
        if self.app_path and self.icon_path and self.name_line_edit.text().strip():
            if self.console_check.isChecked():
                content=f"[Desktop Entry]\nType=Application\nName={self.name_line_edit.text()}\nExec={self.app_path}\nIcon={self.icon_path}\nTerminal=true"
            else:
                content=f"[Desktop Entry]\nType=Application\nName={self.name_line_edit.text()}\nExec={self.app_path}\nIcon={self.icon_path}\nTerminal=false"
        desktop_path = os.path.expanduser("~/.local/share/applications/")
        with open(desktop_path+self.name_line_edit.text()+".desktop", "w") as file:
            file.write(content)
            self.create_button.setText("created")



if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Main_Window()
    window.show()
    sys.exit(app.exec())


# pyinstaller --onefile --noconsole \
# --name CreatShortCut \
# --distpath build_output/dist \
# --workpath build_output/build \
# --specpath build_output \
# main.py