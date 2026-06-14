import os
import re
import string
import psycopg2
import unicodedata
from datetime import datetime
from dotenv import load_dotenv


def remover_pontuacoes(texto):
    """
    Remove as pontuações de um texto.
    :param texto: O texto original com pontuações.
    :return: O texto sem pontuações.
    """
    # Cria uma tabela de tradução que mapeia cada pontuação para None
    tabela_remocao = str.maketrans('', '', string.punctuation)
    
    # Remove as pontuações usando a tabela de tradução
    texto_sem_pontuacoes = texto.translate(tabela_remocao)
    
    return texto_sem_pontuacoes


def remover_diacriticos(texto):
    """
    Remove os diacríticos (acentos, til, etc.) de um texto.
    :param texto: O texto original com diacríticos.
    :return: O texto sem diacríticos.
    """
    # Normaliza o texto para decompor caracteres acentuados
    texto_normalizado = unicodedata.normalize('NFD', texto)
    
    # Remove os caracteres de diacríticos
    texto_sem_diacriticos = ''.join(c for c in texto_normalizado if unicodedata.category(c) != 'Mn')
    
    return texto_sem_diacriticos


# Função para remover todas as letras e deixar apenas números
def remover_letras(texto, numero_anterior):
    # Usando expressão regular para manter apenas os números
    resultado = re.search(r'(\d+)\.', texto)
    
    if resultado:
        return resultado.group(1)
    else:
        return numero_anterior


# Busca a data atual
def data_tempo():
    return datetime.now()


# Roda query para executar o PG
def conecta_pg(sql):
    """
    Roda query para executar

    Parameters:
    Sql = string

    Returns:
    tabela_sql = datatable
    """

    # Carrega as variáveis do ambiente
    load_dotenv(dotenv_path=r"C:\Users\nicol\OneDrive\Cursos online\Treinamento Python - Hashtag\Códigos\Youtube\.env")

    host_database = os.getenv("HOST")
    database_database = os.getenv("DATABASE")
    user_database = os.getenv("USER")
    password_database = os.getenv("PASSWORD")

    host = host_database # Endereço do servidor
    database = database_database  # Nome do banco de dados
    user = user_database  # Nome de usuário para acessar o banco de dados
    password = password_database  # Senha do usuário para acessar o banco de dados
    port = 5432

    # Estabelece a conexão com o banco de dados
    connection = psycopg2.connect(
        host=host,
        database=database,
        user=user,
        password=password,
        port=port
    )

    cursor = connection.cursor()
    cursor.execute(sql)
    tabela_sql = cursor.fetchall()
    cursor.close()
    connection.close()

    # Retorna o resultado da consulta do SQL para o usuário
    return tabela_sql


# Roda query para executar o MySQL
def conecta_pg_insert(sql):
    """
    Roda query para executar o MySQL

    Parameters: 
    sql = string
    """

    # Carrega as variáveis do ambiente
    load_dotenv(dotenv_path=r"C:\Users\nicol\OneDrive\Cursos online\Treinamento Python - Hashtag\Códigos\Youtube\.env")

    host_database = os.getenv("HOST")
    database_database = os.getenv("DATABASE")
    user_database = os.getenv("USER")
    password_database = os.getenv("PASSWORD")

    host = host_database # Endereço do servidor
    database = database_database  # Nome do banco de dados
    user = user_database  # Nome de usuário para acessar o banco de dados
    password = password_database  # Senha do usuário para acessar o banco de dados
    port = 5432

    # Estabelece a conexão com o banco de dados
    connection = psycopg2.connect(
        host=host,
        database=database,
        user=user,
        password=password,
        port=port
    )

    cursor = connection.cursor()
    cursor.execute(sql)
    connection.commit()
    cursor.close()
    connection.close()


# Gera as pastas
def gerador_pastas(caminho_arquivo, titulo):
    numero = 0

    if caminho_arquivo and caminho_arquivo != "":
        for arquivo in os.listdir(caminho_arquivo):
            numero_caminho = remover_letras(arquivo, numero)

            if numero_caminho != "" and numero_caminho != "":
                if int(numero_caminho) > int(numero):
                    numero = int(numero_caminho)

    numero += 1

    if not os.path.exists(rf"{caminho_arquivo}\{numero}. {titulo}"):
        os.mkdir(rf"{caminho_arquivo}\{numero}. {titulo}")

    if not os.path.exists(rf"{caminho_arquivo}\{numero}. {titulo}\Audio"):
        os.mkdir(rf"{caminho_arquivo}\{numero}. {titulo}\Audio")

    if not os.path.exists(rf"{caminho_arquivo}\{numero}. {titulo}\Video"):
        os.mkdir(rf"{caminho_arquivo}\{numero}. {titulo}\Video")
    
    if not os.path.exists(rf"{caminho_arquivo}\{numero}. {titulo}\Imagens"):
        os.mkdir(rf"{caminho_arquivo}\{numero}. {titulo}\Imagens")

    return f"{numero}. {titulo}", rf"{caminho_arquivo}\{numero}. {titulo}\Audio"


def cria_diretorio(tabela, caminho_arquivo):
    data_atual = data_tempo()

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo_salvar_tabela, textos_slides, palavras_chave_tabela, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
        titulo_novo = remover_diacriticos(titulo)
        titulo_novo = remover_pontuacoes(titulo_novo)

        caminho_arquivo_salvar, caminho_salvar_audio = gerador_pastas(caminho_arquivo=caminho_arquivo, titulo=titulo_novo)

        sql_update = f"""update youtube.{tabela} set caminho_arquivo = '{caminho_arquivo_salvar}' where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}' and titulo = '{titulo}'"""

        conecta_pg_insert(sql=sql_update)

        return caminho_arquivo_salvar, caminho_salvar_audio