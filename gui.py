import sys
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QCheckBox, QPushButton, QTextEdit, QLabel, QMessageBox
)
from PyQt6.QtCore import QProcess, Qt
from cleaner import get_tasks

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Arch Linux Cache Cleaner")
        self.resize(700, 500)

        self.tasks = get_tasks()
        self.checkboxes = []
        
        self.current_process = None
        self.task_queue = []

        self.init_ui()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout(central_widget)

        title = QLabel("Select Caches to Clean:")
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(title)

        for task in self.tasks:
            cb = QCheckBox(f"{task.name} - {task.description}")
            if task.id not in ["user_cache", "archclean"]:
                cb.setChecked(True)
                
            if task.id == "archclean":
                cb.stateChanged.connect(lambda state, checkbox=cb: self.check_archclean_installed(checkbox))
                
            self.checkboxes.append((cb, task))
            layout.addWidget(cb)

        btn_layout = QHBoxLayout()
        self.clean_btn = QPushButton("Clean Selected")
        self.clean_btn.clicked.connect(self.start_cleaning)
        btn_layout.addStretch()
        btn_layout.addWidget(self.clean_btn)

        layout.addLayout(btn_layout)

        self.output_area = QTextEdit()
        self.output_area.setReadOnly(True)
        self.output_area.setStyleSheet("background-color: #1e1e1e; color: #d4d4d4; font-family: monospace;")
        layout.addWidget(self.output_area)

    def append_output(self, text):
        if text.strip():
            self.output_area.append(text)
        # Scroll to bottom
        scrollbar = self.output_area.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def check_archclean_installed(self, cb):
        import shutil
        if cb.isChecked():
            if not shutil.which("archclean"):
                QMessageBox.warning(
                    self, 
                    "ArchClean Not Installed", 
                    "The 'archclean' package is not installed on your system.\n\n"
                    "To use this feature, please open your terminal and download it using your AUR helper:\n\n"
                    "yay -S archclean\n\n"
                    "or\n\n"
                    "paru -S archclean"
                )
                cb.blockSignals(True)
                cb.setChecked(False)
                cb.blockSignals(False)

    def start_cleaning(self):
        selected_tasks = []
        for cb, task in self.checkboxes:
            if cb.isChecked():
                selected_tasks.append(task)

        if not selected_tasks:
            QMessageBox.information(self, "No selection", "Please select at least one cache to clean.")
            return

        self.task_queue = selected_tasks
        self.clean_btn.setEnabled(False)
        self.output_area.clear()
        self.append_output("Starting cleanup process...\n")
        
        self.run_next_task()

    def run_next_task(self):
        if not self.task_queue:
            self.append_output("\n--- Cleanup Finished ---")
            self.clean_btn.setEnabled(True)
            return

        task = self.task_queue.pop(0)
        self.append_output(f"\n=> Running: {task.name}")
        self.append_output(f"Command: {' '.join(task.command)}")

        self.current_process = QProcess()
        self.current_process.setProcessChannelMode(QProcess.ProcessChannelMode.MergedChannels)
        self.current_process.readyReadStandardOutput.connect(self.handle_process_output)
        self.current_process.finished.connect(self.handle_process_finished)
        
        prog = task.command[0]
        args = task.command[1:]
        self.current_process.start(prog, args)

    def handle_process_output(self):
        data = self.current_process.readAllStandardOutput()
        stdout = bytes(data).decode("utf8", errors="replace")
        for line in stdout.splitlines():
            self.append_output(line)

    def handle_process_finished(self, exitCode, exitStatus):
        if exitStatus == QProcess.ExitStatus.CrashExit:
            self.append_output("Error: Process crashed.")
        elif exitCode != 0:
            self.append_output(f"Error: Process exited with code {exitCode}")
        else:
            self.append_output("Task completed successfully.")
            
        self.run_next_task()
