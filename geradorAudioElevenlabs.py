import os
import re
import time
import string
import psycopg2
import requests
import unicodedata
from datetime import datetime
from groq import Groq
from dotenv import load_dotenv
# from elevenlabs.client import ElevenLabs
# from elevenlabs import VoiceSettings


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


# Acessa o eleven labs para criação do áudio
def gera_audio(id_voice, texto, caminho_arquivo):
    # Carrega as variáveis do ambiente
    load_dotenv(dotenv_path=r"C:\Users\nicol\OneDrive\Cursos online\Treinamento Python - Hashtag\Códigos\Youtube\.env")

    api_key = os.getenv("ELEVENLABS_API_KEY")

    client = ElevenLabs(api_key=api_key)

    # texto = "Teste"

    audio_response = client.text_to_speech.convert_as_stream(
    voice_id=id_voice,
    output_format="mp3_44100_128", # mp3_44100_128
    text=texto,
    model_id="eleven_multilingual_v2",
    voice_settings=VoiceSettings(
		stability=0.30, # 0.3
		similarity_boost=0.75, # 0.75
		style=0.10, # 0.10
        use_speaker_boost=True,
        speed=0.85,
        ),
    )

    # Converte o áudio gerado (generator) para bytes
    audio_data = b''.join(audio_response)

    # Salva o áudio gerado em um arquivo MP3
    with open(caminho_arquivo, "wb") as f:
        f.write(audio_data)
            
        print(f"Áudio gerado com sucesso e salvo como '{caminho_arquivo}'")


# Função para remover todas as letras e deixar apenas números
def remover_letras(texto, numero_anterior):
    # Usando expressão regular para manter apenas os números
    resultado = re.search(r'(\d+)\.', texto)
    
    if resultado:
        return resultado.group(1)
    else:
        return numero_anterior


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


# Itera sobre os textos
def acessa_resultados_elevenlabs(tabela, id_voice, caminho_salvar_audio):
    data_atual = data_tempo()

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for     pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo_salvar_tabela, textos_slides, palavras_chave_tabela, prompt_blog, comentario_fixado, texto_narrador_revisado in tabela_sql:
        gera_audio(id_voice=id_voice, texto=texto_narrador_revisado, caminho_arquivo=rf"""{caminho_salvar_audio}\{titulo}.mp3""")


# Deleta as informações que não foram usadas
def deletar_informacoes(tabela):
    data_atual = data_tempo()

    sql = f"""delete from youtube.{tabela} where utilizado <> 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    conecta_pg_insert(sql=sql)


if __name__ == "__main__":
    # # Exemplo de uso
    # acessa_resultados(tabela="frequencia_COMPANY_NAME", id_voice="36rVQA1AOIPwpA3Hg1tC", caminho_arquivo=rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Frequência COMPANY_NAME\Vídeos\Áudios")

    # # Exemplo de uso
    # acessa_resultados(tabela="segredos_e_sombras", id_voice="luS7emxs7T0hCBde2NTQ", caminho_arquivo=rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Segredos e Sombras")

    # Exemplo de uso
    acessa_resultados_elevenlabs(tabela="diario_do_dinheiro", id_voice="36rVQA1AOIPwpA3Hg1tC", caminho_arquivo=rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Diário do Dinheiro")