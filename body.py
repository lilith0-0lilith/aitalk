from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel,QTextEdit
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt
from head import ai
name = 'worker'
with open(f'character_message/{name}/{name}_height_message.txt', 'r', encoding='utf-8') as f:
    height = f.read()
    f.close()
with open(f'character_message/{name}/{name}_wight_message.txt', 'r', encoding='utf-8') as f:
    wight = f.read()
    f.close()
class body(QWidget):
    def __init__(self):
        super().__init__()
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setWindowOpacity(0.9)
        self.setWindowFlags(
            Qt.Tool |
            Qt.WindowStaysOnTopHint |
            Qt.FramelessWindowHint
        )
        self.setMinimumSize(10, 10)
        layout = QVBoxLayout()
        self.image_label = QLabel()
        self.image_label.setScaledContents(True)
        pixmap = QPixmap(f"images/{name}.png")
        # 检查图片格式
        print("图片格式:", pixmap.hasAlpha())# 应该有alpha通道
        print("图片大小:", pixmap.size())
        print("是否为空:", pixmap.isNull())
        self.image_label.setPixmap(pixmap)
        self.dialog_box = QTextEdit()
        self.dialog_box.setPlaceholderText("请输入文本...")
        self.dialog_box.setMaximumHeight(30)
        self.answer_label = QTextEdit("")
        self.answer_label.setVisible(True)
        self.answer_label.setReadOnly(True)
        self.answer_label.setMaximumHeight(50)
        self.answer_label.setStyleSheet("""
                    QLabel {
                        background-color: rgba(240, 240, 240, 200);
                        border: 1px solid rgba(150, 150, 150, 150);
                        border-radius: 5px;
                        padding: 5px;
                        font-size: 12px;
                        margin-top: 5px;
                        color: red;
                    }
                """)
        layout.addWidget(self.image_label)
        layout.addWidget(self.dialog_box)
        layout.addWidget(self.answer_label)
        self.setLayout(layout)
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.old_pos = event.globalPosition().toPoint()
    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.LeftButton and hasattr(self, 'old_pos'):
            delta = event.globalPosition().toPoint() - self.old_pos
            self.move(self.x() + delta.x(), self.y() + delta.y())
            self.old_pos = event.globalPosition().toPoint()
    def get_user_input(self):
        ask = self.dialog_box.toPlainText()
        answer = ai(ask,name)
        print(answer)
        self.answer_label.setText(answer)
    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Return and event.modifiers() == Qt.ControlModifier:
            self.answer_label.clear()
            self.get_user_input()
            self.dialog_box.clear()
        else:
            super().keyPressEvent(event)
window_app = QApplication()
window = body()
window.resize(int(f'{wight}'),int(f'{height}'))
window.show()
window_app.exec()