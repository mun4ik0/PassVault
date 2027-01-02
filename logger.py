import logging
from pathlib import Path
from collections import deque

class EventLogger:
    def __init__(self,path : Path):
        self.logger = logging.getLogger(str(path))
        self.logger.setLevel(logging.INFO)
        self.handler = logging.FileHandler(str(path), encoding="utf-8")
        self.logger.addHandler(self.handler)
        self.logger.propagate = False
        self.logs : deque[str] = deque(maxlen=100)

    def log(self,message : str) -> None:
        self.logs.append(message)
        self.logger.info(message)

    def del_handler(self) -> None:
        self.logs.clear()
        self.logger.removeHandler(self.handler)
        self.handler.close()