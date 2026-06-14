import torch
from diffusers import StableDiffusionPipeline
import os
import re
import sys
import time
import psutil
import string
import psycopg2
import requests
import replicate
import unicodedata
import sentencepiece
from datetime import datetime
from groq import Groq
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from dotenv import load_dotenv


# Função para encontrar subprocessos do ChromeDriver
def find_chrome_processes(ppid):
    """
    Função para encontrar subprocessos do ChromeDriver

    Parameters:
    ppid: string

    Returns:
    chrome_pids: list
    """

    chrome_pids = []
    for proc in psutil.process_iter(['pid', 'ppid', 'name']):
        try:
            # Ajusta o nome do processo conforme necessário
            if proc.info['ppid'] == ppid and proc.info['name'].lower() in ['firefox', 'firefox.exe']:
                chrome_pids.append(proc.info['pid'])
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
    return chrome_pids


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
    load_dotenv()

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
    load_dotenv()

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


# Acessa o site
def acessar_site():
    # Configurações para o Firefox
    options = FirefoxOptions()

    # sys.stdout = open(caminho_arquivo, 'w') #AJUSTAR
    user_agent = ("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.182 Safari/537.36")
    # options.add_argument('--headless')  # Executa o Firefox em modo headless (sem interface gráfica)
    options.add_argument("--width=1920")  # Define a largura da janela
    options.add_argument("--height=1080")  # Define a altura da janela
    options.add_argument("--disable-gpu")
    options.add_argument(user_agent)  # Define o user-agent para o Firefox
    options.add_argument('--ignore-certificate-errors')  # Desabilita a verificação de certificado SSL
    # options.add_argument("maximaze-window")

    # Define o serviço do FirefoxDriver
    servico = FirefoxService()

    # Inicia o navegador Firefox com as opções definidas
    navegador = webdriver.Firefox(options=options, service=servico)

    # Maximiza o navegador
    navegador.maximize_window() #Maximiza a tela

    # Obtém o PID do processo do ChromeDriver
    chromedriver_pid = servico.process.pid

    # Encontra subprocessos do ChromeDriver
    chrome_pids = find_chrome_processes(chromedriver_pid)

    return navegador, chrome_pids


def efetua_login(navegador):
    # Carrega as variáveis do ambiente
    load_dotenv()

    login = os.getenv("QWEN_LOGIN")
    senha = os.getenv("QWEN_SENHA")

    # Espera o elemento de logar
    WebDriverWait(navegador, 15).until(EC.presence_of_element_located((By.XPATH, "/html/body/div/div[1]/div/div[3]/div[1]/div[2]/div/div[4]/div/button[1]")))

    # Verifica se o elemento está carregado na página
    botao_login = navegador.find_element(By.XPATH, "/html/body/div/div[1]/div/div[3]/div[1]/div[2]/div/div[4]/div/button[1]")    

    # Clica nos botão por Javascript
    navegador.execute_script("arguments[0].click();", botao_login)

    ### Usuário
    # Espera o elemento de usuário
    WebDriverWait(navegador, 60).until(EC.presence_of_element_located((By.NAME, "email")))

    # Aguarda um tempo
    time.sleep(0.3)

    # Verifica se o elemento está carregado na página
    navegador.find_element(By.NAME, "email").send_keys(str(login))

    # Aguarda um tempo
    time.sleep(0.3)

    ### Senha
    # Espera o elemento de senha
    WebDriverWait(navegador, 60).until(EC.presence_of_element_located((By.NAME, "current-password")))

    # Aguarda um tempo
    time.sleep(0.3)

    # Verifica se o elemento está carregado na página
    navegador.find_element(By.NAME, "current-password").send_keys(str(senha))

    # Aguarda um tempo
    time.sleep(0.3)

    # Espera o elemento de logar
    WebDriverWait(navegador, 15).until(EC.presence_of_element_located((By.XPATH, "/html/body/div/div[1]/div[3]/div[1]/div/div/form/div[4]/button")))

    # Verifica se o elemento está carregado na página
    botao_login = navegador.find_element(By.XPATH, "/html/body/div/div[1]/div[3]/div[1]/div/div/form/div[4]/button")    

    # Clica nos botão por Javascript
    navegador.execute_script("arguments[0].click();", botao_login)

    # Aguarda um tempo
    time.sleep(0.3)


def gera_video(navegador, prompt, numero):
    # Espera o elemento de logar
    WebDriverWait(navegador, 15).until(EC.presence_of_element_located((By.XPATH, "/html/body/div/div[1]/div/div[5]/div[2]/div[1]/div/div/div/div[1]/div/div[2]/div/div[2]/div[1]/div[2]/div[1]/button[4]/button[1]/span")))

    # Verifica se o elemento está carregado na página
    botao_video = navegador.find_element(By.XPATH, "/html/body/div/div[1]/div/div[5]/div[2]/div[1]/div/div/div/div[1]/div/div[2]/div/div[2]/div[1]/div[2]/div[1]/button[4]/button[1]/span")    

    # Clica nos botão por Javascript
    navegador.execute_script("arguments[0].click();", botao_video)

    # Aguarda um tempo
    time.sleep(0.3)

    # Espera o elemento de logar
    WebDriverWait(navegador, 15).until(EC.presence_of_element_located((By.XPATH, "/html/body/div/div[1]/div/div[5]/div[2]/div[1]/div/div/div/div[1]/div/div[2]/div/div[2]/div[1]/div[2]/div[1]/button[4]/button[2]/div")))

    # Verifica se o elemento está carregado na página
    botao_tamanho = navegador.find_element(By.XPATH, "/html/body/div/div[1]/div/div[5]/div[2]/div[1]/div/div/div/div[1]/div/div[2]/div/div[2]/div[1]/div[2]/div[1]/button[4]/button[2]/div")    

    # Clica nos botão por Javascript
    navegador.execute_script("arguments[0].click();", botao_tamanho)

    # Aguarda um tempo
    time.sleep(0.3)

    # Espera o elemento de logar
    WebDriverWait(navegador, 15).until(EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[4]")))

    # Verifica se o elemento está carregado na página
    tipo_16_9 = navegador.find_element(By.XPATH, "/html/body/div[2]/div[4]")    

    # Clica nos botão por Javascript
    navegador.execute_script("arguments[0].click();", tipo_16_9)

    # Aguarda um tempo
    time.sleep(0.3)

    ### Envia o prompt
    # Espera o elemento de senha
    WebDriverWait(navegador, 60).until(EC.presence_of_element_located((By.ID, "chat-input")))

    # Aguarda um tempo
    time.sleep(0.3)

    # Verifica se o elemento está carregado na página
    navegador.find_element(By.ID, "chat-input").send_keys(str(prompt))

    # Aguarda um tempo
    time.sleep(0.3)

    # Espera o elemento de logar
    WebDriverWait(navegador, 15).until(EC.presence_of_element_located((By.ID, "send-message-button")))

    # Verifica se o elemento está carregado na página
    send_message = navegador.find_element(By.ID, "send-message-button")    

    # Clica nos botão por Javascript
    navegador.execute_script("arguments[0].click();", send_message)

    # Aguarda um tempo
    time.sleep(0.3)


def aguarda_geracao_video(navegador, numero):
    numero += int(numero)

    try:
        # Espera o elemento de logar
        WebDriverWait(navegador, 15).until(EC.presence_of_element_located((By.XPATH, f"/html/body/div/div[1]/div/div[5]/div[2]/div[1]/div/div[1]/div/div/div/div[1]/div[{numero}]/div/div[2]/div[2]/div[1]/div/div/div/div[2]")))

        # Verifica se o elemento está carregado na página
        regenerate = navegador.find_element(By.XPATH, f"/html/body/div/div[1]/div/div[5]/div[2]/div[1]/div/div[1]/div/div/div/div[1]/div[{numero}]/div/div[2]/div[2]/div[2]/div[5]/button")    

        # Clica nos botão por Javascript
        navegador.execute_script("arguments[0].click();", regenerate)

    except:
        pass

    # Espera o elemento de carreCOMPANY_NAME
    WebDriverWait(navegador, 600).until(EC.presence_of_element_located((By.XPATH, f"/html/body/div[1]/div[1]/div/div[5]/div[2]/div[1]/div/div[1]/div/div/div/div[1]/div[{numero}]/div/div[2]/div[2]/div[2]/div/div[1]/div[1]")))

    # Verifica se o elemento está carregado na página
    botao_download = navegador.find_element(By.XPATH, f"/html/body/div[1]/div[1]/div/div[5]/div[2]/div[1]/div/div[1]/div/div/div/div[1]/div[{numero}]/div/div[2]/div[2]/div[2]/div/div[1]/div[1]")

    # Clica nos botão por Javascript
    navegador.execute_script("arguments[0].click();", botao_download)


def gerar_imagem(navegador, caminho_arquivo, prompt, numero):
    gera_video(navegador=navegador, prompt=prompt, numero=numero)

    time.sleep(1)


# Itera sobre os textos
def acessa_resultados(tabela, caminho_arquivo):
    data_atual = data_tempo()

    navegador, firefox_pids = acessar_site()

    url = "https://chat.qwenlm.ai/"

    navegador.get(url=url)

    time.sleep(1)

    efetua_login(navegador)

    time.sleep(1)

    numero = 1

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo_tabela, textos_slides, palavras_chave, prompt_blog, comentario_fixado in tabela_sql:
        titulo_novo = remover_diacriticos(titulo)
        titulo_novo = remover_pontuacoes(titulo_novo)

        prompt_imagens_divididas = prompt_imagens.split("\n")

        caminho_salvar = rf"{caminho_arquivo}\{caminho_arquivo_tabela}\Imagens"

        for prompt in prompt_imagens_divididas:
            if prompt != "":
                gerar_imagem(navegador=navegador, caminho_arquivo=caminho_salvar, prompt=prompt, numero=numero)

                numero += 1

        # gerar_imagem(caminho_arquivo=caminho_salvar, prompt=str(thumbnail).replace('"', ""), numero="Thumbnail")

        break


if __name__ == "__main__":
    # Exemplo de uso
    # acessa_resultados(tabela="frequencia_COMPANY_NAME", id_voice="36rVQA1AOIPwpA3Hg1tC", caminho_arquivo=rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Frequência COMPANY_NAME\Vídeos\Áudios")

    acessa_resultados(tabela="segredos_e_sombras", caminho_arquivo=rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Segredos e Sombras")