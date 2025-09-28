import sys,re
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QTextEdit, QPushButton, QGroupBox, QVBoxLayout, QHBoxLayout
)
from PyQt5.QtGui import QIcon
from highlighter import CommentHighlighter
from outputwindow import OutputWindow
from PyQt5.QtWidgets import QMessageBox
from style_sheet import style_sheet
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.registers = { f"x{i}": 0 for i in range(32) }
        self.registers["x0"] = 0
        self.pc = 0

        self.memory = {}
        self.load_memory_from_file("memory.txt")  

        self.setWindowTitle("Computer Workshop project")
        self.setGeometry(200, 100, 1400, 800)

        self.central = QWidget()
        self.setCentralWidget(self.central)

        self.setStyleSheet(style_sheet)

        self.layout = QHBoxLayout()
        self.central.setLayout(self.layout)

        self.setupLeftPanel()
        self.setupRightPanel()
        self.setupButtons()

        self.show()

    def setupLeftPanel(self):
        self.code_group = QGroupBox("Assembly Code Editor")
        vbox = QVBoxLayout()

        self.text_edit = QTextEdit()
        self.text_edit.setPlaceholderText("Write your assembly code here...")
        self.highlighter = CommentHighlighter(self.text_edit.document())
        vbox.addWidget(self.text_edit)

        self.code_group.setLayout(vbox)
        self.layout.addWidget(self.code_group, 2)

    def setupRightPanel(self):
        self.help_group = QGroupBox("Help")
        vbox = QVBoxLayout()

        self.help_text = QTextEdit()
        self.help_text.setReadOnly(True)
        self.help_text.setText("""
 **Assembly Code Simulator**

 Supported Instructions:
  • R-Type: add, sub, and, or, slt
  • I-Type: addi, ori, slti, lw, jalr
  • S-Type: sw
  • J-Type: jal
  • B-Type: beq, bne
  • U-Type: lui

 Use '#' to write comments.
""")
        vbox.addWidget(self.help_text)

        self.help_group.setLayout(vbox)
        self.layout.addWidget(self.help_group, 1)

    def setupButtons(self):
        self.btn_layout = QHBoxLayout()

        self.submit_btn = QPushButton("Submit")
        self.submit_btn.setIcon(QIcon.fromTheme("media-playback-start"))
        self.submit_btn.clicked.connect(self.submit)

        self.clear_btn = QPushButton("Clear")
        self.clear_btn.setIcon(QIcon.fromTheme("edit-clear"))
        self.clear_btn.clicked.connect(self.clear)

        self.exit_btn = QPushButton("Exit")
        self.exit_btn.setIcon(QIcon.fromTheme("application-exit"))
        self.exit_btn.clicked.connect(self.exit)

        self.btn_layout.addWidget(self.submit_btn)
        self.btn_layout.addWidget(self.clear_btn)
        self.btn_layout.addWidget(self.exit_btn)

        self.layout.addLayout(self.btn_layout)

    def load_memory_from_file(self, filename):
        try:
            with open(filename, 'r') as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith("#"):
                        continue
                    address, value = line.split(":")
                    self.memory[int(address.strip())] = int(value.strip())
        except FileNotFoundError:
            print(f"Memory file {filename} not found. Starting with empty memory.")

        
        
        
    def load_memory_from_file(self, filename):
        try:
            with open(filename, 'r') as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith("#"):
                        continue
                    address, value = line.split(":")
                    self.memory[int(address.strip())] = int(value.strip())
        except FileNotFoundError:
            print(f"Memory file {filename} not found. Starting with empty memory.")  

    def exit(self):
        self.close()

    def submit(self):
        code = self.text_edit.toPlainText()
        lines = code.strip().split('\n')
        self.pc = 0  
        output_text=""
        v_lines=[]
        for line in lines:
            line = line.strip()
            v_lines.append(line)
           
        
        while(self.pc<4*len(v_lines)):
          
            line=v_lines[self.pc//4]
            if not line or line.startswith("#"):
                self.pc+=4
                continue
        
            parts = line.split(None, 1)
            opcode = parts[0]
            operands_raw = parts[1] if len(parts) > 1 else ""
            jump=False

            if opcode in ["add", "sub", "and", "or", "slt"]:
                operands = [op.strip().strip(',') for op in operands_raw.split(',') if op.strip().strip(',') != ""]
                rd, rs1, rs2 = operands
                if rd != "x0":
                    if opcode == "add":
                        self.registers[rd] = self.registers[rs1] + self.registers[rs2]
                    elif opcode == "sub":
                        self.registers[rd] = self.registers[rs1] - self.registers[rs2]
                    elif opcode == "and":
                        self.registers[rd] = self.registers[rs1] & self.registers[rs2]
                    elif opcode == "or":
                        self.registers[rd] = self.registers[rs1] | self.registers[rs2]
                    elif opcode == "slt":
                        self.registers[rd] = 1 if self.registers[rs1] < self.registers[rs2] else 0

            elif opcode in ["addi", "ori", "slti"]:
                operands = [op.strip().strip(',') for op in operands_raw.split(',') if op.strip().strip(',') != ""]
                rd, rs1, imm = operands
                imm = int(imm)
                if rd != "x0":
                    if opcode == "addi":
                        self.registers[rd] = self.registers[rs1] + imm
                    elif opcode == "ori":
                        self.registers[rd] = self.registers[rs1] | imm
                    elif opcode == "slti":
                        self.registers[rd] = 1 if self.registers[rs1] < imm else 0

            elif opcode == "lw":
              
                operands = [op.strip() for op in re.split(r'[(),]', operands_raw) if op.strip() != ""]
         
                rd = operands[0]
                offset = int(operands[1])
               
                base=operands[2]
                addr = self.registers[base] + offset
                self.registers[rd] = self.memory.get(addr, 0)

            elif opcode == "sw":
          
                operands = [op.strip() for op in re.split(r'[(),]', operands_raw) if op.strip() != ""]
                rs2 = operands[0]
                offset = int(operands[1])
               
                base=operands[2]
                addr = self.registers[base] + offset
                self.memory[addr] = self.registers[rs2]


            elif opcode == "jalr":
                operands = [op.strip().strip(',') for op in operands_raw.split(',') if op.strip().strip(',') != ""]
            
                rd, rs1, imm = operands
                imm = int(imm)
                if rd != "x0":
                    self.registers[rd] = self.pc + 4
                self.pc = self.registers[rs1] + imm
                jump=True
                

            elif opcode == "jal":
                operands = [op.strip().strip(',') for op in operands_raw.split(',') if op.strip().strip(',') != ""]
                rd, imm = operands
                imm = int(imm)
                if rd != "x0":
                    self.registers[rd] = self.pc + 4
                self.pc += imm
                jump=True

            elif opcode == "beq":
                operands = [op.strip().strip(',') for op in operands_raw.split(',') if op.strip().strip(',') != ""]
                rs1, rs2, imm = operands
                imm = int(imm)
                if self.registers[rs1] == self.registers[rs2]:
                    self.pc += imm

            elif opcode == "bne":
                operands = [op.strip().strip(',') for op in operands_raw.split(',') if op.strip().strip(',') != ""]
                rs1, rs2, imm = operands
                imm = int(imm)
                if self.registers[rs1] != self.registers[rs2]:
                    self.pc += imm
                    jump=True

            elif opcode == "lui":
                operands = [op.strip().strip(',') for op in operands_raw.split(',') if op.strip().strip(',') != ""]
                rd, imm = operands
                imm = int(imm, 0)  
                if rd != "x0":
                    self.registers[rd] = imm << 12
            else:
                msg = QMessageBox()
                msg.setIcon(QMessageBox.Critical)
                msg.setWindowTitle("Error")
                msg.setText(f"The instruction '{opcode}' is not supported!")
                msg.exec_()
                break   
                      
                                
            if(not jump):
                self.pc += 4
            
            output_text += f"PC: {self.pc}\nRegisters: {self.registers}\nMemory: {self.memory}\n\n"
            
        self.output_window = OutputWindow(output_text)
        self.output_window.show()    


    def clear(self):
        self.text_edit.clear()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ex = MainWindow()
    sys.exit(app.exec_())
