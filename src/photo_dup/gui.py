import sys
import os
from typing import Dict, List
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QPushButton, QLabel, QFileDialog, 
                               QTextEdit, QMessageBox)
from PySide6.QtCore import QThread, Signal, Slot
from .scanner import scan_for_duplicates
from .manager import process_duplicates

class Worker(QThread):
    finished = Signal(str)
    error = Signal(str)
    log = Signal(str)

    def __init__(self, scan_dir: str, output_dir: str):
        super().__init__()
        self.scan_dir = scan_dir
        self.output_dir = output_dir

    def run(self):
        try:
            self.log.emit(f"Scanning {self.scan_dir} for duplicates...")
            duplicates = scan_for_duplicates(self.scan_dir)
            if not duplicates:
                self.log.emit("No duplicates found.")
            else:
                self.log.emit(f"Found {len(duplicates)} groups of duplicates. Processing...")
                process_duplicates(duplicates, self.output_dir)
                self.log.emit("Processing complete.")
            self.finished.emit("Done")
        except Exception as e:
            self.error.emit(str(e))

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Photo Duplicate Scanner")
        self.resize(600, 400)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # Source Directory Selection
        source_layout = QHBoxLayout()
        self.source_label = QLabel("Source Directory: Not Selected")
        source_btn = QPushButton("Select Source")
        source_btn.clicked.connect(self.select_source)
        source_layout.addWidget(self.source_label)
        source_layout.addWidget(source_btn)
        layout.addLayout(source_layout)

        # Output Directory Selection
        output_layout = QHBoxLayout()
        self.output_label = QLabel("Output Directory: Not Selected")
        output_btn = QPushButton("Select Output")
        output_btn.clicked.connect(self.select_output)
        output_layout.addWidget(self.output_label)
        output_layout.addWidget(output_btn)
        layout.addLayout(output_layout)

        # Scan Button
        self.scan_btn = QPushButton("Scan & Move Duplicates")
        self.scan_btn.clicked.connect(self.start_scan)
        self.scan_btn.setEnabled(False)
        layout.addWidget(self.scan_btn)

        # Log Area
        self.log_area = QTextEdit()
        self.log_area.setReadOnly(True)
        layout.addWidget(self.log_area)

        self.source_dir = ""
        self.output_dir = ""

    def select_source(self):
        directory = QFileDialog.getExistingDirectory(self, "Select Source Directory")
        if directory:
            self.source_dir = directory
            self.source_label.setText(f"Source: {directory}")
            self.check_ready()

    def select_output(self):
        directory = QFileDialog.getExistingDirectory(self, "Select Output Directory")
        if directory:
            self.output_dir = directory
            self.output_label.setText(f"Output: {directory}")
            self.check_ready()

    def check_ready(self):
        self.scan_btn.setEnabled(bool(self.source_dir and self.output_dir))

    def start_scan(self):
        self.scan_btn.setEnabled(False)
        self.log_area.append("Starting scan...")
        
        self.worker = Worker(self.source_dir, self.output_dir)
        self.worker.log.connect(self.log_area.append)
        self.worker.finished.connect(self.on_scan_finished)
        self.worker.error.connect(self.on_scan_error)
        self.worker.start()

    @Slot(str)
    def on_scan_finished(self, msg):
        self.scan_btn.setEnabled(True)
        QMessageBox.information(self, "Success", "Scan and move operation completed successfully!")

    @Slot(str)
    def on_scan_error(self, err):
        self.scan_btn.setEnabled(True)
        QMessageBox.critical(self, "Error", f"An error occurred:\n{err}")

def run_gui():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
