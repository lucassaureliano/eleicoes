from datetime import datetime
from etl.extract import download_data
from etl.transform import clean_file
import logging
import os

LOG_DIR = "log"
os.makedirs(LOG_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIR, f"{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log")
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

def main():
    for year in range(1994, 2023, 4):
        success = download_data(year)
        if not success:
            logging.error(f"Falha ao baixar e processar os arquivos do ano {year}")
            continue
        clean_file(year)

if __name__ == "__main__":
    main()