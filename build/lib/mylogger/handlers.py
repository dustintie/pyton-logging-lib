import socket

class ConsoleHandler:
    def emit(self, record):
        print(
            f"[{record.timestamp}] "
            f"[{record.level}] "
            f"[{record.logger}] "
            f"{record.message}"
        )


class FileHandler:
    def __init__(self, filename):
        self.filename = filename

    def emit(self, record):
        with open(self.filename, "a", encoding="utf-8") as file:
            file.write(
                f"[{record.timestamp}] "
                f"[{record.level}] "
                f"[{record.logger}] "
                f"{record.message}\n"
            )


class SocketHandler:
    def __init__(self, host, port):
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.connect((host, port))

    def emit(self, record):
        message = (
            f"[{record.timestamp}] "
            f"[{record.level}] "
            f"[{record.logger}] "
            f"{record.message}\n"
        )

        self.socket.sendall(message.encode("utf-8"))

    def close(self):
        self.socket.close()