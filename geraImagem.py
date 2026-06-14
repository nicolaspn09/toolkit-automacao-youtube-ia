import torch
from diffusers import StableDiffusionPipeline
import os
import re
import time
import string
import psycopg2
import requests
import replicate
import unicodedata
import sentencepiece
from datetime import datetime
from groq import Groq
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


# Função para chamar o Groq
def chamar_groq_nao_criativo(system, prompt):
    # Carrega as variáveis do ambiente
    load_dotenv()

    api_key = os.getenv('GROQ_API_KEY')

    client = Groq(api_key=api_key)

    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": f"{system}"
            },
            {
                "role": "user",
                "content": f"{prompt}",
            }
        ],

        # The language model which will generate the completion.
        model="llama-3.3-70b-versatile",
        temperature=0,
        stream=False,
    )

    return chat_completion.choices[0].message.content


# Gerador de imagem
def gerar_imagem(caminho_arquivo, prompt, numero):
    # Carregar o modelo
    # modelo_id = "runwayml/stable-diffusion-v1-5"
    # modelo_id = "dreamlike-art/dreamlike-photoreal-2.0"
    # modelo_id = "stabilityai/stable-diffusion-2-1-base"
    # modelo_id = "SG161222/Realistic_Vision_V2.0"
    modelo_id = "CompVis/stable-diffusion-v1-4"
    dispositivo = "cuda" if torch.cuda.is_available() else "cpu"
    pipeline = StableDiffusionPipeline.from_pretrained(modelo_id, torch_dtype=torch.float16 if dispositivo == "cuda" else torch.float32)
    pipeline.to(dispositivo)

    system = f"""
    Estrutura para descrever seu pedido:

    Descrição detalhada da cena principal: Comece explicando o cenário e o foco principal da imagem. Inclua informações sobre o ambiente, tema, cores predominantes, e elementos visuais específicos.
    Estilo artístico ou atmosfera: Se deseja um visual específico, especifique o estilo (realista, futurista, anime, pintura a óleo, etc.) e a iluminação (suave, dramática, luz do dia, neon).
    Detalhes adicionais importantes: Foco em objetos, roupas, expressões faciais, posição corporal, ou qualquer elemento extra que seja relevante.
    Composição visual: Direções sobre o enquadramento (plano fechado, corpo inteiro, paisagem horizontal, retrato).
    Me retorne apenas o texto para enviar ao gerador de imagem, sem informações adicionais.
    Deixe o prompt com apenas 77 tokens.
    
    Exemplo de Prompt Detalhado:
    Um avião clássico de hélice sobrevoando um vasto oceano azul, com ondas suaves e reflexos dourados da luz do sol. O estilo é realista, com cores vibrantes e detalhes finos. Enquadramento horizontal, capturando o avião e a imensidão do oceano até o horizonte. Iluminação suave com sombras sutis e um brilho quente destacando o avião e a paisagem marítima.
    """

    prompt_groq = f"Contexto: {prompt}"

    prompt = chamar_groq_nao_criativo(system=system, prompt=prompt_groq)

    # Prompt de entrada
    prompt = (
        prompt
    )

    # Gerar a imagem
    # image = pipeline(prompt).images[0]
    # image = pipeline(prompt, height=1080, width=1920, num_inference_steps=50, guidance_scale=10).images[0]
    image = pipeline(prompt, num_inference_steps=50, guidance_scale=10).images[0]

    prompt = remover_diacriticos(prompt[:10])
    prompt = remover_pontuacoes(prompt)

    # Salvar a imagem
    image.save(rf"{caminho_arquivo}\{str(numero)}. {prompt}.png")


    # NÃO FUNCIONAL
    # pipe = FluxPipeline.from_pretrained("black-forest-labs/FLUX.1-schnell", torch_dtype=torch.float16)
    # pipe.enable_model_cpu_offload() #save some VRAM by offloading the model to CPU. Remove this if you have enough GPU power

    # prompt = prompt
    # image = pipe(
    #     prompt,
    #     height=1920,
    #     width=1080,
    #     guidance_scale=3.5,
    #     num_inference_steps=20,
    #     max_sequence_length=512,
    #     generator=torch.Generator("cpu").manual_seed(0)
    # ).images[0]

    # prompt = remover_diacriticos(prompt[:10])
    # prompt = remover_pontuacoes(prompt)

    # image.save(rf"{caminho_arquivo}\{str(numero)}. {prompt}.png")


def gerar_imagem_replicate(caminho_arquivo, prompt, numero):
    system = f"""
    Estrutura para descrever seu pedido:

    Descrição detalhada da cena principal: Comece explicando o cenário e o foco principal da imagem. Inclua informações sobre o ambiente, tema, cores predominantes, e elementos visuais específicos.
    Estilo artístico ou atmosfera: Se deseja um visual específico, especifique o estilo (realista, futurista, anime, pintura a óleo, etc.) e a iluminação (suave, dramática, luz do dia, neon).
    Detalhes adicionais importantes: Foco em objetos, roupas, expressões faciais, posição corporal, ou qualquer elemento extra que seja relevante.
    Composição visual: Direções sobre o enquadramento (plano fechado, corpo inteiro, paisagem horizontal, retrato).
    Me retorne apenas o texto para enviar ao gerador de imagem, sem informações adicionais.
    Deixe o prompt com apenas 70 tokens, seja bem específico no modelo para gerar a imagem o mais próximo possível do contexto que vou te passar.
    
    Exemplo de Prompt Detalhado:
    Um avião clássico de hélice sobrevoando um vasto oceano azul, com ondas suaves e reflexos dourados da luz do sol. O estilo é realista, com cores vibrantes e detalhes finos. Enquadramento horizontal, capturando o avião e a imensidão do oceano até o horizonte. Iluminação suave com sombras sutis e um brilho quente destacando o avião e a paisagem marítima.
    """

    prompt_groq = f"Contexto: {prompt}"

    prompt = chamar_groq_nao_criativo(system=system, prompt=prompt_groq)

    replicate_api = replicate.Client(api_token = 'REMOVED_FOR_GITHUB')
    
    output = replicate_api.run(
    "meta/meta-llama-3.1-405b-instruct",
    input={"prompt": prompt}
    )

    # A resposta contém a URL da imagem gerada
    image_url = output[0]  # A URL para a imagem gerada

    # Baixar a imagem da URL
    img_data = requests.get(output).content
    
    # Save the generated image
    with open(rf"{caminho_arquivo}\{str(numero)}. {prompt}.png", "wb") as f:
        f.write(output[0].read())



# Itera sobre os textos
def acessa_resultados(tabela, caminho_arquivo):
    data_atual = data_tempo()

    numero = 1

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo_tabela in tabela_sql:
        titulo_novo = remover_diacriticos(titulo)
        titulo_novo = remover_pontuacoes(titulo_novo)

        prompt_imagens_divididas = prompt_imagens.split("\n")

        caminho_salvar = rf"{caminho_arquivo}\{caminho_arquivo_tabela}\Imagens"

        for prompt in prompt_imagens_divididas:
            if prompt != "":
                gerar_imagem(caminho_arquivo=caminho_salvar, prompt=prompt, numero=numero)

                numero += 1

        # gerar_imagem(caminho_arquivo=caminho_salvar, prompt=str(thumbnail).replace('"', ""), numero="Thumbnail")

        break
        


if __name__ == "__main__":
    # Exemplo de uso
    # acessa_resultados(tabela="frequencia_COMPANY_NAME", id_voice="36rVQA1AOIPwpA3Hg1tC", caminho_arquivo=rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Frequência COMPANY_NAME\Vídeos\Áudios")

    acessa_resultados(tabela="segredos_e_sombras", caminho_arquivo=rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Hallucination Hub")