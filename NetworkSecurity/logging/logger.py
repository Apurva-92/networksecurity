import logging
import os
from datetime import datetime

LOG_FILE = f"{datetime.now().strftime('%m-%d_%Y_%H-%M-%S')}.log"

logs_path = os.path.join(os.getcwd(), "logs", LOG_FILE)
os.makedirs(os.path.dirname(logs_path), exist_ok=True)

log_file_path = os.path.join(logs_path)

logging.basicConfig(
    filename=log_file_path,
    format='[%(asctime)s] %(levelname)s - %(message)s',
    level=logging.INFO,
)