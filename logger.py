import os
from datetime import datetime

class Logger:
    def __init__(self, file_path="logs/crawler.log"):
        os.makedirs("logs", exist_ok=True)
        self.file_path = file_path

    def log(self, level, msg):
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        line = f"{ts} | {level:<5} | {msg}"
        print(line)
        with open(self.file_path, "a") as f:
            f.write(line + "\n")

    def info(self, msg): self.log("INFO", msg)
    def error(self, msg): self.log("ERROR", msg)
    def debug(self, msg): self.log("DEBUG", msg)