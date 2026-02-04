import os
import pandas as pd
import logging

def clean_file(year):
    logging.info(f"Iniciando processamento do ano de {year}")
    file_processed = os.path.join("data", "processed", f"{year}.parquet")
    if os.path.exists(file_processed):
        logging.info("Arquivo já processado")
        return
    file_path = os.path.join("data", "raw", "csv", f"votacao_candidato_munzona_{year}_BRASIL.csv")
    cols = ['cd_eleicao','ano_eleicao','nm_tipo_eleicao','nr_turno','ds_eleicao','dt_eleicao','tp_abrangencia','nm_municipio','sg_uf','ds_cargo','nr_candidato','nm_candidato','nm_urna_candidato','nm_social_candidato','sg_partido','nm_partido','qt_votos_nominais']
    logging.info("Processando CSV")
    try:
        df = pd.read_csv(file_path, encoding="latin1", sep=";", usecols=lambda c: c.strip().lower() in cols)
    except Exception as e:
        logging.error(f"Erro ao ler CSV: {e}")
        return
    df.columns = df.columns.str.strip().str.lower()
    df["qt_votos_nominais"] = (pd.to_numeric(df["qt_votos_nominais"], errors="coerce").fillna(0).astype("Int64"))
    df = df.sort_values(by=["sg_uf", "nm_municipio", "nm_candidato","nr_turno", "dt_eleicao", "ds_cargo"])
    df_agrupado = (df.groupby(["nm_municipio", "sg_uf", "nm_candidato", "nr_turno", "ds_cargo"], as_index=False).agg({col: ('sum' if col == 'qt_votos_nominais' else 'first') for col in df.columns if col not in ['nm_municipio', 'sg_uf', 'nm_candidato', 'nr_turno', 'ds_cargo']}))
    df_agrupado = df_agrupado[cols]
    df_agrupado = df_agrupado.rename(columns={"qt_votos_nominais": "qt_votos"})
    os.makedirs(os.path.join("data", "processed"), exist_ok=True)
    logging.info(f"Salvando dados tratados, com {len(df_agrupado)} registros")
    df_agrupado.to_parquet(os.path.join("data", "processed", f"{year}.parquet"), index=False)
    logging.info(f"Processamento concluido para o ano de {year}")