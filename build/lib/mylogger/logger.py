
from datetime import datetime
from .record import LogRecord

class Logger:
    def __init__(self, name):
        self.name = name
        self.handlers = []

    def add_handler(self, handler):
        self.handlers.append(handler)

    def info(self, message):
        self._log("INFO", message)

    def debug(self, message):
        self._log("DEBUG", message)
    
    def warning(self, message):
        self._log("WARNING", message)

    def error(self, message):
        self._log("ERROR", message)

    def _log(self, level, message):
        record = LogRecord(
            timestamp=datetime.now(),
            level=level,
            logger=self.name,
            message=message
    )
        for handler in self.handlers:
            handler.emit(record)

    