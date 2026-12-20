from src.transformacao import transformar_times, transformar_partidas
import pandas as pd

def test_quantidade_times():
    df = transformar_times()

    assert len(df) == 20


def test_qualidade_colunas():
    df = transformar_times()

    assert df.shape[1] == 8

def test_ids_times_unicos():
    df = transformar_times()

    assert df["id_time"].nunique() == len(df)

def test_sem_valores_nulos_times():
    df = transformar_times()

    assert df.isna().sum(axis= 1).sum() == 0

def test_nomes_colunas_times():
    df = transformar_times()

    lista_times = ['id_time', 'nome', 'nome_abreviado', 'sigla', 'pais', 'ano_fundacao',
       'estadio', 'ultima_atualizacao']
    
    assert list(df.columns) == lista_times




def test_quantidade_partidas():
    df = transformar_partidas()

    assert len(df) == 380

def test_ids_partidas_unicos():
    df = transformar_partidas()

    assert df["id_partida"].nunique() == len(df)

def test_sem_valores_nulos_partidas():
    df = transformar_partidas()

    assert df.isna().sum().sum() == 0

def test_colunas_partidas():
    df = transformar_partidas()

    assert len(df.columns) == 10

def test_nomes_colunas_partidas():
    df = transformar_partidas()

    lista = ['id_partida', 'data_partida', 'rodada', 'status', 'competicao',
       'time_mandante', 'time_visitante', 'gols_mandante', 'gols_visitante',
       'resultado']

    assert (set(df.columns)) == set(lista)

def test_tipo_dado_idpartida():
    df = transformar_partidas()

    assert df["id_partida"].dtype == 'int64'

def test_tipo_dado_data_partidas():
    df = transformar_partidas()

    assert pd.api.types.is_datetime64_any_dtype(df['data_partida'].dtype)
    assert str(df["data_partida"].dt.tz) == "UTC"