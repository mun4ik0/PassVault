import logging
from pathlib import Path


class EventLogger:
    def __init__(self,path : Path):
        self.logger = logging.getLogger(__name__)
        self.logger.setLevel(logging.INFO)
        self.handler = logging.FileHandler(str(path))
        self.logger.addHandler(self.handler)
        self.logs : list[str] = []

    def log(self,message : str) -> None:
        self.logs.append(message)
        self.logger.info(message)
        if len(self.logs) > 100:
            self.logs = self.logs[-100:]





    def del_handler(self,path : Path) -> None:
        self.logs = []
        if path.is_file():
            self.handler.close()
            self.logger.removeHandler(self.handler)


