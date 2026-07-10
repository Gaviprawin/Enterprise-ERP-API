import os
import logging

LOG_FOLDER = "logs"

os.makedirs(
    LOG_FOLDER,
    exist_ok=True
)

logging.basicConfig(
    filename=os.path.join(LOG_FOLDER, "erp.log"),
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("ERP")