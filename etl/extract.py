import os
import requests
from tqdm import tqdm
import zipfile
import logging

def download_data(year) -> bool:
    logging.info(f"Iniciando download para o ano de {year}")
    base_url = f"https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_candidato_munzona/votacao_candidato_munzona_{year}.zip"
    folder = os.path.join(".", "data", "raw", "zip")
    os.makedirs(folder, exist_ok=True)
    file_name = os.path.join(folder, f"{year}.zip")
    if os.path.exists(file_name):
        logging.info(f"arquivo {year}.zip já baixado")
        return True
    try:
        with requests.get(base_url, stream=True, timeout=60) as response:
            response.raise_for_status()
            file_size = int(response.headers.get('content-length', 0))
            total = file_size if file_size > 0 else None
            with open(file_name, "wb") as f, tqdm(total=total, unit="B", unit_scale=True, desc=f"Baixando {year}") as pbar:
                for chunk in response.iter_content(chunk_size=4*1024*1024):
                    if chunk:
                        f.write(chunk)
                        pbar.update(len(chunk))
    except requests.RequestException:
        logging.exception(f"Erro ao baixar os dados do ano de {year}")
        return False
    try:
        with zipfile.ZipFile(file_name, "r") as zip_ref:
            file_to_extract = f"votacao_candidato_munzona_{year}_BRASIL.csv"
            if file_to_extract not in zip_ref.namelist():
                logging.warning("Arquivo CSV não encontrado no zip")
                return False
            logging.info("Extraindo arquivo CSV")
            extract_dir = os.path.join("data", "raw", "csv")
            os.makedirs(extract_dir, exist_ok=True)
            zip_ref.extract(file_to_extract, extract_dir)
            logging.info("Arquivo extraído com sucesso")
            return True
    except zipfile.BadZipFile:
        logging.exception(f"Erro ao extrair o zip.")
        return False