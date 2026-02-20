import sys, os
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QPushButton, QHBoxLayout
from PySide6.QtCore import Qt, QEvent, QTimer
from PySide6.QtGui import QIcon

path = r"C:\Program Files (x86)\Grinding Gear Games\Path of Exile\logs\LatestClient.txt"

LABS = [
    ("Normal Lab", 33),
    ("Cruel Lab", 55),
    ("Merciless Lab", 68),
    ("Eternal Lab", 75),
]

class App(QWidget):
    def __init__(self):
        super().__init__()
        self.current_level = 0
        self.area_level = 0

        self.setFixedSize(256, 256)
        self.setWindowFlags(Qt.Window | Qt.WindowMinimizeButtonHint | Qt.WindowMaximizeButtonHint | Qt.WindowCloseButtonHint)
        self.setWindowTitle("PoE Level Tracker")

        # carregamento seguro dos ícones
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        self.icon_gray = QIcon(os.path.join(BASE_DIR, "gray.ico"))
        self.icon_green = QIcon(os.path.join(BASE_DIR, "green.ico"))
        self.icon_red = QIcon(os.path.join(BASE_DIR, "red.ico"))
        self.setWindowIcon(self.icon_gray)

        self.label_title = QLabel("PoE Level Tracker")
        self.label_title.setAlignment(Qt.AlignCenter)

        self.label1 = QLabel("Current Level: ?")
        self.label2 = QLabel("Area Level: ?")
        self.label3 = QLabel("")
        self.label3.setAlignment(Qt.AlignCenter)
        self.label3.setStyleSheet("font-size: 16px;")

        self.lab_labels = []
        for name, lvl in LABS:
            l = QLabel(f"{name} - {lvl}")
            l.setStyleSheet("color: gray")
            self.lab_labels.append(l)

        self.start_btn = QPushButton("Start")
        self.stop_btn = QPushButton("Stop")
        self.stop_btn.setEnabled(False)

        self.start_btn.clicked.connect(self.start)
        self.stop_btn.clicked.connect(self.stop)

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.start_btn)
        btn_layout.addWidget(self.stop_btn)

        layout = QVBoxLayout()
        layout.addWidget(self.label_title)
        layout.addWidget(self.label1)
        layout.addWidget(self.label2)
        layout.addWidget(self.label3)
        for l in self.lab_labels:
            layout.addWidget(l)
        layout.addStretch()
        layout.addLayout(btn_layout)
        self.setLayout(layout)

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_levels)

    def changeEvent(self, event):
        if event.type() == QEvent.WindowStateChange and self.isMaximized():
            self.showNormal()

    def read_file(self):
        current = None
        area = None
        try:
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                lines = f.readlines()
            for line in reversed(lines):
                if current is None and "is now level" in line:
                    current = int(line.split("is now level")[1].strip())
                if area is None and "Generating level" in line and "area" in line:
                    area = int(line.split("Generating level")[1].split("area")[0].strip())
                if current is not None and area is not None:
                    break
        except FileNotFoundError:
            pass
        return current, area

    def update_labs(self):
        for (name, lvl), label in zip(LABS, self.lab_labels):
            if self.current_level >= lvl:
                label.setStyleSheet("color: green")
            else:
                label.setStyleSheet("color: gray")

    def update_ui(self, not_found=False):
        self.label1.setText(f"Current Level: {self.current_level if self.current_level else '?'}")
        self.label2.setText(f"Area Level: {self.area_level if self.area_level else '?'}")

        if not_found:
            self.label3.setText("Not Found! Searching...")
            self.label3.setStyleSheet("color: red; font-size: 16px;")
            self.setWindowIcon(self.icon_gray)
            return

        ok = self.current_level >= self.area_level
        self.label3.setText("Ok" if ok else "Underlevel")
        self.label3.setStyleSheet(f"color: {'green' if ok else 'red'}; font-size: 16px;")
        self.setWindowTitle(f"{self.current_level}/{self.area_level} - {'Ok' if ok else 'Underlevel'}")
        self.setWindowIcon(self.icon_green if ok else self.icon_red)
        self.update_labs()

    def update_levels(self):
        c, a = self.read_file()
        if c is None or a is None:
            self.update_ui(not_found=True)
            return
        self.current_level = c
        self.area_level = a
        self.update_ui()

    def start(self):
        self.timer.start(1000)
        self.start_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
        self.setWindowIcon(self.icon_gray)

    def stop(self):
        self.timer.stop()
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self.label3.setText("")
        self.label3.setStyleSheet("")
        self.setWindowTitle("PoE Level Tracker")
        self.setWindowIcon(self.icon_gray)

if __name__ == "__main__":
    app = QApplication.instance()
    if app is None:
        app = QApplication(sys.argv)
    w = App()
    w.show()
    sys.exit(app.exec())