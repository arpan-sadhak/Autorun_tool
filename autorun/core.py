import os
import sys
import time
import subprocess
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class AutoReloadHandler(FileSystemEventHandler):
    def __init__(self, file_to_run):
        self.file_to_run = os.path.abspath(file_to_run)
        self.process = None
        self.last_run = 0

    def clear_console(self):
        os.system("cls" if os.name == "nt" else "clear")

    def start_process(self):
        if self.process:
            self.process.terminate()
            self.process.wait()

        self.clear_console()
        print(f"Running: {self.file_to_run}\n")

        self.process = subprocess.Popen(
            [sys.executable, self.file_to_run]
        )

    def on_modified(self, event):
        changed_file = os.path.abspath(event.src_path)

        if changed_file != self.file_to_run:
            return

        now = time.time()
        if now - self.last_run < 1:
            return

        self.last_run = now
        print("\nFile changed. Reloading...\n")
        self.start_process()

def start(file_to_run):
    if not os.path.isfile(file_to_run):
        print(f"Error: '{file_to_run}' not found.")
        return

    if not file_to_run.endswith(".py"):
        print("Error: Only Python files are supported.")
        return

    handler = AutoReloadHandler(file_to_run)
    observer = Observer()

    watch_dir = os.path.dirname(os.path.abspath(file_to_run)) or "."
    observer.schedule(handler, path=watch_dir, recursive=False)

    handler.start_process()
    observer.start()

    print(f"Watching: {file_to_run}\n")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

        if handler.process:
            handler.process.terminate()
            handler.process.wait()

    observer.join()
