import pandas as pd
import json
from src.transformacao import transformar_partidas, transformar_times
import logging

logging.basicConfig(level=logging.INFO,format="%(asctime)s - %(levelname)s - %(name)s - %(message)s")

partidas = transformar_partidas()
times = transformar_times()




def validar_duplicidade(df: pd.DataFrame, coluna: str = "id") -> bool:
    duplicadas = df[coluna].duplicated().sum()
    validacao = condicional(duplicadas,"Duplicidades")
    return validacao
    

def validar_nulos(df: pd.DataFrame) -> bool:
    nulos = df.isna().sum()
    nulos_linha = df.isna().any(axis=1).sum()
    validacao = condicional(nulos_linha, "Nulos")

    return validacao

def validar_valores_distintos(df: pd.DataFrame, coluna: str) -> int:
    distintos = df[coluna].nunique()

    return distintos

def validar_gols(df: pd.DataFrame) -> tuple:
    #Verificação de gols negativos para mandantes
    gol_mandante = (df["gols_mandante"] < 0).sum()

    #Verificação de gols negativos para visitantes
    gol_visitante = (df["gols_visitante"] < 0).sum()

    #Verificação de vitórias dos mandantes
    vitoria_mandante = ((df["gols_mandante"] > df["gols_visitante"]) & (df["resultado"] != "HOME_TEAM")).sum()

    #Verificação de vitória dos visitantes
    vitoria_visitante = ((df["gols_visitante"] > df["gols_mandante"]) & (df["resultado"] != "AWAY_TEAM")).sum()

    #Verificacao de partidas empatadas
    empates = ((df["gols_visitante"] == df["gols_mandante"]) & (df["resultado"] != "DRAW")).sum()

    #Enviar vários return
    return {
        "gols_mandantes_negativos": gol_mandante,
        "gols_visitante_negativos": gol_visitante,
        "vitoria_visitante": vitoria_visitante,
        "vitoria_mandante": vitoria_mandante,
        "empates": empates
    }


def validar_datas(df:pd.DataFrame) -> tuple:
    data_max = df["data_partida"].max()
    data_min = df["data_partida"].min()

    return data_max, data_min

def condicional(resultado: int, nome_validacao: str) -> bool:
    
    if resultado == 0:
        logging.info("Validação %s aprovada. Nenhum problema encontrado.", nome_validacao)
        return True
    else:
        logging.error("Validação %s reprovada. Problemas encontrados: %s", nome_validacao, resultado)
        raise ValueError(f"Encontrados {resultado}, problema(s) na validação: {nome_validacao}" )



duplicadas = validar_duplicidade(times,"id_time")
nulor = validar_nulos(times)
valores_unicos = validar_valores_distintos(times,"nome")
print(f"Valores unicos {valores_unicos}")












