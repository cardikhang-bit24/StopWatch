import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from PyQt5.QtCore import Qt, QTimer, QTime
class Stop_Watch(QWidget):
    def __init__(self):
        super().__init__()
        self.time_label = QLabel("00:00:00.00", self)
        self.timer = QTimer(self)
        self.time = QTime(0,0,0,0)
        self.start_button= QPushButton("Start", self)
        self.stop_button = QPushButton("Stop", self)
        self.restart_button = QPushButton("Restart", self)
        self.initUI()
    def initUI(self):
        self.setWindowTitle("STOP WATCH")
        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)
        hbox= QHBoxLayout()
        hbox.addWidget(self.start_button)
        hbox.addWidget(self.stop_button)
        hbox.addWidget(self.restart_button)
        vbox.addLayout(hbox)
        self.time_label.setAlignment(Qt.AlignCenter)
        self.setStyleSheet("""
                    QPushButton, QLabel {
                                    padding:20px;
                                    font-family:Arial;
                                    font-weight: bold;
                    }
                    QPushButton{
                                    font-size:50px;
                    }
                    QLabel{
                                    background-color:green;
                                    font-size: 150px;
                    }
                    """)
        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)
        self.restart_button.clicked.connect(self.restart)
        self.timer.timeout.connect(self.update_time)
    def start(self):
        self.timer.start(10)
    def stop(self):
        self.timer.stop()
    def restart(self):
        self.timer.stop()
        self.time = QTime(0,0,0,0)
        self.time_label.setText(self.format_time(self.time))
    def format_time(self, time):
        hours = time.hour()
        minutes = time.minute()
        seconds = time.second()
        millisecond = time.msec() //10
        return f"{hours:02}:{minutes:02}:{seconds:02}.{millisecond:02}"
    def update_time(self):
        self.time= self.time.addMSecs(10)
        self.time_label.setText(self.format_time(self.time))
if __name__ == '__main__':
    app = QApplication(sys.argv)
    Stopwatch = Stop_Watch()
    Stopwatch.show()
    sys.exit(app.exec_())
