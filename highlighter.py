from PyQt5.QtGui import QSyntaxHighlighter, QTextCharFormat, QColor
from PyQt5.QtCore import Qt, QRegExp

class CommentHighlighter(QSyntaxHighlighter):
    def __init__(self, parent=None):
        super(CommentHighlighter, self).__init__(parent)

      
        self.commentFormat = QTextCharFormat()
        self.commentFormat.setForeground(QColor("green"))
        self.commentFormat.setFontItalic(True)
        self.commentPattern = QRegExp("^#.*")

    def highlightBlock(self, text):
        if self.commentPattern.exactMatch(text.strip()):
            self.setFormat(0, len(text), self.commentFormat)
