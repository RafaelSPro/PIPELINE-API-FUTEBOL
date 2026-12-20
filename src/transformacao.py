import pandas as pd
import json
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO,format="%(asctime)s - %(levelname)s - %(name)s - %(message)s")


def transformar_partidas() -> pd.DataFrame:
    with open("data/bronze/partidas/dados_partidas2026.json", 'r') as arquivo:
        dados = json.load(arquivo)


    df_partidas = pd.json_normalize(dados["matches"])

    df_partidas_silver = df_partidas[['id', 'utcDate','matchday','status','competition.name','homeTeam.name','awayTeam.name','score.fullTime.home','score.fullTime.away', 'score.winner']]

    partidas = df_partidas_silver.rename(columns={"id":"id_partida","utcDate":"data_partida","matchday":"rodada","status":"status","competition.name":"competicao","homeTeam.name":"time_mandante","awayTeam.name":"time_visitante","score.fullTime.home":"gols_mandante","score.fullTime.away":"gols_visitante","score.winner":"resultado"})

    #Conversão para datatime
    partidas["data_partida"] = pd.to_datetime(partidas["data_partida"])
    


    return partidas

def validacao_exploratoria(df: pd.DataFrame) : 
    #informações do dataFrame
    df.info()
    #Qtd de nulos por coluna
    print(df.isna().sum())
    #mostrar cabeçalho do dataFrame
    print(df.head())

    #Contagem dos valores pertencentes a essa coluna
    print(df["status"].value_counts())
    #Comparandos status, gols mandante, gols visitante e o resultado
    print(df[["status", "gols_mandante", "gols_visitante", "resultado"]].head(10))
    #Exibir os valores distintos da coluna resultado, incluindo valores nulos
    print(df["resultado"].value_counts(dropna=False))
    #Descrição da coluna data_partida
    print(df["data_partida"].describe())
    #Soma de valores de data que estão duplicatos/repetidos
    print(df["data_partida"].duplicated().sum())

    #Filtra todas as data de partidas, incluindo as que estão com valores nulo, trazendo coluna time mandante, time visitante ordenando por data da partida
    print(
        df[df["data_partida"].duplicated(keep=False)]
        [["data_partida", "time_mandante", "time_visitante"]]
        .sort_values("data_partida")
        .head(10))
    #Faz uma comparação lógica se os times que aparecem como visistante também aparece como mandante  
    mandantes = set(df["time_mandante"].unique())
    visitantes = set(df["time_visitante"].unique())
    print("Equipes presentes nas duas colunas", mandantes == visitantes)
    #Ordena por rodada da 1 até a 38
    print(df["rodada"].value_counts().sort_index())
    #Se um mesmo time pode ser mandante e visitante, ou se ja, se enfrentar
    print(
        (df["time_mandante"] == df["time_visitante"]).sum())

def transformar_times() -> pd.DataFrame:
    
    with open("data/bronze/times/dados_times2026.json", 'r', encoding="utf-8") as arquivo:
        dados = json.load(arquivo)


    df_times = pd.json_normalize(dados["teams"])
    df_times = df_times[["id","name","shortName","tla","area.name","founded","venue","lastUpdated"]]
    
    df_times = df_times.rename(columns={"id":"id_time","name":"nome","shortName":"nome_abreviado","tla":"sigla","area.name":"pais","founded":"ano_fundacao","venue":"estadio","lastUpdated":"ultima_atualizacao"})

    df_times["ultima_atualizacao"] = pd.to_datetime(df_times["ultima_atualizacao"])

    return df_times


def salvar_parquet(df: pd.DataFrame, caminho: str):
    
    qtd = df.shape[0]
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    
    df.to_parquet(caminho, index=False)

    
    logging.info("Arquivo salvo com sucesso: %s | Registros: %s", caminho,qtd)




df = transformar_partidas()
print(df.columns)

df_times = transformar_times()
print(df_times.columns)


#if __name__ == "__main__":
   # df = transformar_partidas()
    #caminho_partidas = "data/prata/partidas/partidas_silver.parquet"
    #salvar_parquet(df, caminho_partidas)
    #df_times = transformar_times()
    #caminho_times = "data/prata/times/times_silver.parquet"
    #salvar_parquet(df_times,caminho_times)
    #df = pd.read_parquet("data/prata/times/times_silver.parquet")
    #print(df.dtypes)
    #print(df.shape())