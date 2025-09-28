from PyQt5.QtWidgets import QMainWindow, QTextEdit

class OutputWindow(QMainWindow):
    def __init__(self, output_text):
        super().__init__()
        self.setWindowTitle("Execution Output")
        self.setGeometry(200, 200, 800, 600)

        self.text_output = QTextEdit(self)
        self.text_output.setReadOnly(True)
        self.text_output.setText(output_text)
        self.setCentralWidget(self.text_output)
