import logging
import os
from datetime import datetime

## Create logs file if not exists
log_dir = 'logs'
os.makedirs(log_dir, exist_ok=True)

# Log file name
log_file = f"{datetime.now().strftime('%Y_%m_%d_%H_%M_%S')}.log"
log_path = os.path.join(log_dir, log_file)

## Logging configuration
logging.basicConfig(
    filename=log_path,
    format="[ %(asctime)s ] %(levelname)s %(name)s : %(message)s",
    level=logging.INFO
)