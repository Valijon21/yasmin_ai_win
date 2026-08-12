import logging
import os
import sys
from logging.handlers import RotatingFileHandler

def setup_logger():
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
        
    logger = logging.getLogger("Jarvis")
    logger.setLevel(logging.DEBUG)
    
    # Avoid duplicating handlers if setup_logger is called multiple times
    if logger.handlers:
        return logger
        
    # Professional Detailed Formatter
    formatter = logging.Formatter(
        '[%(asctime)s] [%(levelname)-8s] [%(threadName)s] [%(module)s:%(lineno)d] - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # File Handler with Rotation (Max 5MB per file, keeps last 3 backups)
    file_handler = RotatingFileHandler(
        os.path.join(log_dir, "jarvis.log"), 
        maxBytes=5 * 1024 * 1024, 
        backupCount=3, 
        encoding='utf-8'
    )
    file_handler.setLevel(logging.DEBUG)  # File gets everything, including debug
    file_handler.setFormatter(formatter)
    
    # Console Handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO) # Console only gets info and errors
    console_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    # Capture absolutely ALL unhandled system exceptions
    def handle_exception(exc_type, exc_value, exc_traceback):
        if issubclass(exc_type, KeyboardInterrupt):
            sys.__excepthook__(exc_type, exc_value, exc_traceback)
            return
        logger.critical("Kutilmagan xatolik (Unhandled exception):", exc_info=(exc_type, exc_value, exc_traceback))
        
    sys.excepthook = handle_exception
    
    logger.debug("Logger tizimi professional darajada ishga tushirildi.")
    return logger

logger = setup_logger()
