import requests
import logging
import json
from config.config import FUTEBOL_DATA_KEY

logging.basicConfig(level=logging.INFO,format="%(asctime)s - %(levelname)s - %(name)s - %(message)s")



url1 = "https://api.football-data.org/v4/competitions/BSA/matches"
url2 = "https://api.football-data.org/v4/competitions/BSA/teams"


headers= {
    "X-Auth-Token": FUTEBOL_DATA_KEY
 }

params= {
   "season": 2026
}


def requisicao(url:str, headers:dict, params:dict, timeout: int =10) ->  dict | None:

   try:
      response = requests.get(url, headers=headers, params=params, timeout=timeout)
      response.raise_for_status()
      data = response.json()
      return data
   except requests.HTTPError as erro:
      logging.warning(f"Erro http: {erro} | Status: {response.status_code}")
      return None
   except requests.RequestException as erro:
      logging.warning(f"Falha de rede/conexão: {erro}")
      return None   

def salvar_json(data: dict, caminho: str) -> None:
   
   with open(caminho, "w", encoding="utf-8") as arquivo:
      json.dump(data,arquivo,ensure_ascii=False, indent=4)

def info_partidas() -> None:
   data_info_partidas = requisicao(url1, headers, params)

   if data_info_partidas is not None:
      logging.info("Dados consumidos com sucesso, arquivo com dados!")
      caminho = "data/bronze/partidas/dados_partidas2026.json"
      salvar_json(data_info_partidas,caminho)
   else:
      logging.warning("Arquivo vazio")

def info_times() -> None:

   data_info_times = requisicao(url2, headers, params)

   if data_info_times is not None:
      logging.info("Dados consumidos com sucesso, arquivo com dados!")
      caminho = "data/bronze/times/dados_times2026.json"
      salvar_json(data_info_times,caminho)
   else:
      logging.warning("Arquivo vazio")

   

info_partidas()
info_times()
