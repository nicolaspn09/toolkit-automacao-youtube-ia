import os
import requests
import shutil
import psycopg2
from datetime import datetime
from dotenv import load_dotenv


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


def gera_imagens_videos(tabela, caminho_arquivo):
    data_atual = data_tempo()

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for pk, titulo, descricao, url_tabela, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo_tabela, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado in tabela_sql:
        # Carrega as variáveis do ambiente
        load_dotenv(dotenv_path=r"C:\Users\nicol\OneDrive\Cursos online\Treinamento Python - Hashtag\Códigos\Youtube\.env")

        api_key = os.getenv("PEXXELS_API_KEY")
        url = "https://api.pexels.com/videos/search"

        palavra_dividida = str(palavras_chave).split(",")
        
        for palavra in palavra_dividida:
            palavra = str(palavra).strip()

            # Parâmetros da requisição
            params = {
                "query": palavra,
                "per_page": 1,
                "orientation": "landscape"
            }

            # Cabeçalhos da requisição
            headers = {
                "Authorization": api_key
            }

            # Fazendo a requisição GET
            response = requests.get(url, headers=headers, params=params)

            # Verificando a resposta
            if response.status_code == 200:
                data = response.json()

                numero = 0
                lista = []

                # Filtrando vídeos com largura >= 1920 e altura >= 1080
                for video in data['videos']:
                    for video_file in video['video_files']:
                        if video_file['width'] >= 1920 and video_file['height'] >= 1080:
                            # Exibindo a URL do vídeo que atende aos critérios
                            print(f"Video URL: {video_file['link']}")
                            
                            # Pegando o ID do vídeo
                            video_id = video['id']
                            
                            # Fazendo o download do vídeo
                            download_url = f"https://api.pexels.com/videos/videos/{video_id}"
                            download_response = requests.get(download_url, headers=headers, stream=True)
                            
                            if download_response.status_code == 200:
                                # Convertendo a resposta em JSON para acessar as informações dos arquivos de vídeo
                                download_data = download_response.json()

                                # Percorrendo os arquivos de vídeo para verificar se a qualidade é HD
                                for video_file in download_data['video_files']:
                                    if video_file['quality'] == 'hd':
                                        video_download_url = video_file['link']
                                        
                                        # Fazendo o download do vídeo HD
                                        video_download_response = requests.get(video_download_url, headers=headers, stream=True)
                                        
                                        if video_download_response.status_code == 200:
                                            numero += 1

                                            if video_id not in lista:                                           
                                                # Salvando o vídeo localmente
                                                with open(rf"{caminho_arquivo}\video_{video_id}_{palavra}_{numero}.mp4", 'wb') as file:
                                                    shutil.copyfileobj(video_download_response.raw, file)

                                                    lista.append(video_id)
                                                
                                                break
            
            else:
                print(f"Erro na requisição: {response.status_code}, {response.text}")