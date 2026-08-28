from mylogger import Logger, ConsoleHandler, FileHandler, SocketHandler


logger = Logger("Test")
logger.add_handler(ConsoleHandler())

# writes to file - creates file if not file found with filename
logger.add_handler(FileHandler("app.log"))

# server must run on address
#logger.add_handler(SocketHandler("127.0.0.1", 5000))

logger.info("Library funktioniert")