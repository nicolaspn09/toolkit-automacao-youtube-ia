import os
import re
import json
import psycopg2
import requests
from datetime import datetime
from newspaper import Article
from dotenv import load_dotenv
from groq import Groq
import google.generativeai as genai
from langchain_groq import ChatGroq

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


def acessa_new_api(assunto):
    # URL da API
    url = "https://newsapi.org/v2/everything"
    # Parâmetros da requisição
    params = {
        'q': assunto,  # Palavra-chave para buscar artigos
        'apiKey': '630efc7b9ca344a08e8a8aac6a9d56f8',  # Chave da API
        'language': 'pt'  # Para buscar notícias em português
    }

    artigos = {}

    # Fazendo a requisição GET
    response = requests.get(url, params=params)

    # Verificando o status da resposta
    if response.status_code == 200:
        # Convertendo a resposta para JSON
        data = response.json()
        # Armazenando os artigos
        for article in data.get('articles', []):
            if article['title'] != None and "Removed" not in article['title']:
                try:
                    # Usando newspaper3k para pegar o conteúdo completo do artigo
                    article_url = article['url']
                    full_article = Article(article_url)
                    full_article.download()
                    full_article.parse()

                    if "Failed" not in full_article.text:
                        # Adicionando o artigo ao dicionário
                        artigos[article['title']] = {
                            "description": article['description'],
                            "url": article['url'],
                            "content": full_article.text if full_article.text else "Content could not be fetched."
                        }
                except Exception as e:
                    pass
    else:
        print(f"Erro: {response.status_code} - {response.text}")

    return artigos  # Retorna o dicionário com os artigos


# Função para chamar o Gemini
def chamar_gemini(prompt):
    # Carrega as variáveis do ambiente
    load_dotenv()

    api_key = os.getenv('GEMINI_API_KEY')

    genai.configure(api_key=api_key)

    model = genai.GenerativeModel('gemini-1.5-flash')

    # Gerar conteúdo usando o modelo Gemini
    response = model.generate_content(
        [prompt],
        stream=True,
        generation_config = genai.GenerationConfig(
        temperature=0,
        )
    )

    # Resolve a resposta do modelo
    response.resolve()

    # Retorna o texto gerado
    return str(response.text).replace("\n", "")


# Função para chamar o Gemini
def chamar_gemini_criativo(prompt):
    # Carrega as variáveis do ambiente
    load_dotenv()

    api_key = os.getenv('GEMINI_API_KEY')

    genai.configure(api_key=api_key)

    model = genai.GenerativeModel('gemini-1.5-flash')

    # Gerar conteúdo usando o modelo Gemini
    response = model.generate_content(
        [prompt],
        stream=True,
        generation_config = genai.GenerationConfig(
        temperature=0.8,
        )
    )

    # Resolve a resposta do modelo
    response.resolve()

    # Retorna o texto gerado
    return str(response.text).replace("\n", "")


# Função para chamar o Groq
def chamar_groq(system, prompt):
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
        # model="llama-3.3-70b-versatile",
        model = "llama-3.2-90b-vision-preview",
        temperature=0,
        stream=False,
    )

    return chat_completion.choices[0].message.content


# Função para chamar o Groq
def chamar_groq_criativo(system, prompt):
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
        temperature=0.8,
        stream=False,
    )

    return chat_completion.choices[0].message.content


def chamar_groq_langchain(system, prompt):
    load_dotenv()
    api_key = os.getenv('GROQ_API_KEY')
    os.environ["GROQ_API_KEY"] = api_key

    # Modelo mais robusto
    model = ChatGroq(
        model="qwen-qwq-32b" #deepseek-r1-distill-llama-70b #qwen-qwq-32b #llama-3.3-70b-versatile
        )

    messages = [
        {"role": "system", "content": f"{system}"},
        {"role": "user", "content": f"{prompt}"},
    ]

    response = model.invoke(messages)

    return response.content


# # Converte a saída
# def converte_saida(texto):
#     texto = texto.replace("json", "").strip()

#     # Limpeza da resposta para manter apenas JSON
#     match = re.search(r'\[.*\]', texto, re.DOTALL)

#     if match:
#         json_text = match.group(0).replace("'", '"')  # Substituir aspas simples por aspas duplas
#         try:
#             conteudos = json.loads(json_text)  # Carregar como JSON

#             return conteudos
        
#         except json.JSONDecodeError as e:
#             return False
#     else:
#         return False
    

def converte_saida(texto):
    try:
        # Tentar converter diretamente como JSON, substituindo aspas simples por duplas
        conteudo = json.loads(texto.replace("'", '"'))
        return [conteudo] if isinstance(conteudo, dict) else conteudo
    except json.JSONDecodeError:
        pass  # Seguir para abordagem alternativa

    # Tentar criar JSON a partir do formato de dicionário manual com chaves e valores
    try:
        pattern = r"'([^']+)':\s*'([^']*)'"  # Expressão regular para pares 'chave': 'valor'
        matches = re.findall(pattern, texto)
        json_data = {chave: valor for chave, valor in matches}
        return [json_data] if json_data else []
    except Exception as e:
        return {"erro": f"Falha ao converter saída: {e}"}


# Definir o agente LangChain para processar e realizar curadoria
def realizar_curadoria(canal, descricao_canal, noticias=None):
    if noticias:
        noticias_formatadas = "\n".join([f"{titulo}: {dados['description']}" for titulo, dados in noticias.items()])
        
        prompt = f"""
        Você é um curador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é "{descricao_canal}".
        Abaixo estão as notícias mais relevantes que podem ser interessantes para criar conteúdo no canal.
        Por favor, filtre as notícias mais relevantes e forneça uma lista formatada para o canal.

        Notícias:
        {noticias_formatadas[:6000]}

        Resposta:
        """

        system = f"""
        Você é um curador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é "{descricao_canal}".
        Abaixo estão as notícias mais relevantes que podem ser interessantes para criar conteúdo no canal.
        Por favor, filtre as notícias mais relevantes e forneça uma lista formatada para o canal.
        """

        prompt_groq = f"""
        Notícias:
        {noticias_formatadas[:6000]}

        Resposta:
        """
        
        # resposta_curadoria = chamar_gemini(prompt)
        # resposta_curadoria = chamar_groq(system=system, prompt=prompt_groq)
        resposta_curadoria = chamar_groq_langchain(system=system, prompt=prompt_groq)

        if "</think>" in resposta_curadoria:
            resposta_curadoria_dividido = resposta_curadoria.split("</think>")
            resposta_curadoria = resposta_curadoria_dividido[1]
            resposta_curadoria = resposta_curadoria.strip()

    else:
        prompt = f"""
        Você é um curador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é "{descricao_canal}".  
        Quero que você encontre **vários conteúdos criativos e relevantes** para serem abordados no canal. O objetivo é criar tópicos que prendam a atenção do espectador do começo ao fim.  
        Por favor, forneça a saída como uma **lista de dicionários**. Cada dicionário deve seguir exatamente o seguinte formato:
            'title': 'title',
            'description': 'description',
            'url': 'url',
            'content': 'content'

        Seja criativo! Você pode inventar histórias cativantes ou cenários fictícios, mas sempre mantendo o foco no tema do canal. Crie pelo menos **10 ideias de conteúdo**.

        Deixe a resposta EXATAMENTE no formato que te passei abaixo:

        Formato de Resposta:
            'title': 'title',
            'description': 'description',
            'url': 'url',
            'content': 'content'
        """

        system = f"""
        Você é um curador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é "{descricao_canal}".  
        Quero que você encontre **vários conteúdos criativos e relevantes** para serem abordados no canal. O objetivo é criar tópicos que prendam a atenção do espectador do começo ao fim.  
        Por favor, forneça a saída como uma **lista de dicionários**. Cada dicionário deve seguir exatamente o seguinte formato:
            'title': 'title',
            'description': 'description',
            'url': 'url',
            'content': 'content'

        Seja criativo! Você pode inventar histórias cativantes ou cenários fictícios, mas sempre mantendo o foco no tema do canal. Crie pelo menos **10 ideias de conteúdo**.
        """

        prompt_groq = f"""
        Deixe a resposta EXATAMENTE no formato que te passei abaixo:

        Formato de Resposta:
            'title': 'title',
            'description': 'description',
            'url': 'url',
            'content': 'content'
        """

        # resposta_curadoria = chamar_gemini_criativo(prompt)
        # resposta_curadoria = chamar_groq_criativo(system=system, prompt=prompt_groq)
        resposta_curadoria = chamar_groq_langchain(system=system, prompt=prompt_groq)

        if "</think>" in resposta_curadoria:
            resposta_curadoria_dividido = resposta_curadoria.split("</think>")
            resposta_curadoria = resposta_curadoria_dividido[1]
            resposta_curadoria = resposta_curadoria.strip()
    
    return resposta_curadoria


# Definir o agente LangChain para processar e realizar curadoria
def realizar_curadoria_criativa(canal, descricao_canal, noticias=None):
    if noticias:
        noticias_formatadas = "\n".join([f"{titulo}: {dados['description']}" for titulo, dados in noticias.items()])
        
        prompt = f"""
        Você é um curador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é "{descricao_canal}".
        Abaixo estão as notícias mais relevantes que podem ser interessantes para criar conteúdo no canal.
        Por favor, filtre as notícias mais relevantes e forneça uma lista formatada para o canal.

        Notícias:
        {noticias_formatadas[:6000]}

        Resposta:
        """

        system = f"""
        Você é um curador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é "{descricao_canal}".
        Abaixo estão as notícias mais relevantes que podem ser interessantes para criar conteúdo no canal.
        Por favor, filtre as notícias mais relevantes e forneça uma lista formatada para o canal.
        """

        prompt_groq = f"""
        Notícias:
        {noticias_formatadas[:6000]}

        Resposta:
        """
        
        # resposta_curadoria = chamar_gemini(prompt)
        # resposta_curadoria = chamar_groq(system=system, prompt=prompt_groq)
        resposta_curadoria = chamar_groq_langchain(system=system, prompt=prompt_groq)

        if "</think>" in resposta_curadoria:
            resposta_curadoria_dividido = resposta_curadoria.split("</think>")
            resposta_curadoria = resposta_curadoria_dividido[1]
            resposta_curadoria = resposta_curadoria.strip()

    else:
        prompt = f"""
        Você é um curador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é "{descricao_canal}".  
        Quero que você encontre **vários conteúdos criativos e relevantes** para serem abordados no canal. O objetivo é criar tópicos que prendam a atenção do espectador do começo ao fim.  
        Por favor, forneça a saída como uma **lista de dicionários**. Cada dicionário deve seguir exatamente o seguinte formato:
            'title': 'title',
            'description': 'description',
            'url': 'url',
            'content': 'content'

        Seja criativo! Você pode inventar histórias cativantes ou cenários fictícios, mas sempre mantendo o foco no tema do canal. Crie pelo menos **10 ideias de conteúdo**.

        Deixe a resposta EXATAMENTE no formato que te passei abaixo:

        Formato de Resposta:
            'title': 'title',
            'description': 'description',
            'url': 'url',
            'content': 'content'
        """
    
        system = f"""
        Você é um curador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é "{descricao_canal}".  
        Quero que você encontre **vários conteúdos criativos e relevantes** para serem abordados no canal. O objetivo é criar tópicos que prendam a atenção do espectador do começo ao fim.  
        Por favor, forneça a saída como uma **lista de dicionários**. Cada dicionário deve seguir exatamente o seguinte formato:
            'title': 'title',
            'description': 'description',
            'url': 'url',
            'content': 'content'

        Seja criativo! Você pode inventar histórias cativantes ou cenários fictícios, mas sempre mantendo o foco no tema do canal. Crie pelo menos **10 ideias de conteúdo**.
        """

        prompt_groq = f"""
        Deixe a resposta EXATAMENTE no formato que te passei abaixo:

        Formato de Resposta:
            'title': 'title',
            'description': 'description',
            'url': 'url',
            'content': 'content'
        """

        # resposta_curadoria = chamar_gemini_criativo(prompt)
        # resposta_curadoria = chamar_groq_criativo(system=system, prompt=prompt_groq)
        resposta_curadoria = chamar_groq_langchain(system=system, prompt=prompt_groq)

        if "</think>" in resposta_curadoria:
            resposta_curadoria_dividido = resposta_curadoria.split("</think>")
            resposta_curadoria = resposta_curadoria_dividido[1]
            resposta_curadoria = resposta_curadoria.strip()
    
    return resposta_curadoria


# Definir o agente LangChain para processar e realizar curadoria
def realizar_curadoria_criativa_inventada(canal, descricao_canal, noticias=None):
    if noticias:
        noticias_formatadas = "\n".join([f"{titulo}: {dados['description']}" for titulo, dados in noticias.items()])
        
        prompt = f"""
        Você é um curador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é "{descricao_canal}".
        Abaixo estão as notícias mais relevantes que podem ser interessantes para criar conteúdo no canal.
        Por favor, filtre as notícias mais relevantes e forneça uma lista formatada para o canal.

        Notícias:
        {noticias_formatadas[:6000]}

        Resposta:
        """

        system = f"""
        Você é um curador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é "{descricao_canal}".
        Abaixo estão as notícias mais relevantes que podem ser interessantes para criar conteúdo no canal.
        Por favor, filtre as notícias mais relevantes e forneça uma lista formatada para o canal.
        """

        prompt_groq = f"""
        Notícias:
        {noticias_formatadas[:6000]}

        Resposta:
        """
        
        # resposta_curadoria = chamar_gemini(prompt)
        # resposta_curadoria = chamar_groq(system=system, prompt=prompt_groq)
        resposta_curadoria = chamar_groq_langchain(system=system, prompt=prompt_groq)

        if "</think>" in resposta_curadoria:
            resposta_curadoria_dividido = resposta_curadoria.split("</think>")
            resposta_curadoria = resposta_curadoria_dividido[1]
            resposta_curadoria = resposta_curadoria.strip()

    else:
        prompt = f"""
        Você é um curador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é "{descricao_canal}".  
        Quero que você encontre **vários conteúdos criativos e relevantes** para serem abordados no canal. O objetivo é criar tópicos que prendam a atenção do espectador do começo ao fim. Seja criativo, crie vários conteúdos utilizando a sua criatividade, não precisam ser assuntos reais, você pode criar de acordo com sua criatividade.
        Por favor, forneça a saída como uma **lista de dicionários**. Cada dicionário deve seguir exatamente o seguinte formato:
            'title': 'title',
            'description': 'description',
            'url': 'url',
            'content': 'content'

        Seja criativo! Você pode inventar histórias cativantes ou cenários fictícios, mas sempre mantendo o foco no tema do canal. Crie pelo menos **10 ideias de conteúdo**.

        Deixe a resposta EXATAMENTE no formato que te passei abaixo:

        Formato de Resposta:
            'title': 'title',
            'description': 'description',
            'url': 'url',
            'content': 'content'
        """
    
        system = f"""
        Você é um curador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é "{descricao_canal}".  
        Quero que você encontre **vários conteúdos criativos e relevantes** para serem abordados no canal. O objetivo é criar tópicos que prendam a atenção do espectador do começo ao fim. Seja criativo, crie vários conteúdos utilizando a sua criatividade, não precisam ser assuntos reais, você pode criar de acordo com sua criatividade.
        Por favor, forneça a saída como uma **lista de dicionários**. Cada dicionário deve seguir exatamente o seguinte formato:
            'title': 'title',
            'description': 'description',
            'url': 'url',
            'content': 'content'

        Seja criativo! Você pode inventar histórias cativantes ou cenários fictícios, mas sempre mantendo o foco no tema do canal. Crie pelo menos **10 ideias de conteúdo**.
        """

        prompt_groq = f"""
        Deixe a resposta EXATAMENTE no formato que te passei abaixo:

        Formato de Resposta:
            'title': 'title',
            'description': 'description',
            'url': 'url',
            'content': 'content'
        """

        # resposta_curadoria = chamar_gemini_criativo(prompt)
        # resposta_curadoria = chamar_groq_criativo(system=system, prompt=prompt_groq)
        resposta_curadoria = chamar_groq_langchain(system=system, prompt=prompt_groq)

        if "</think>" in resposta_curadoria:
            resposta_curadoria_dividido = resposta_curadoria.split("</think>")
            resposta_curadoria = resposta_curadoria_dividido[1]
            resposta_curadoria = resposta_curadoria.strip()
    
    return resposta_curadoria


# Converte os dados
def converte_dados(titulo, descricao, url, conteudo):
    titulo = str(titulo).replace("'", "").strip()
    descricao = str(descricao).replace("'", "").strip()
    url = str(url).replace("'", "").strip()
    conteudo = str(conteudo).replace("'", "").strip()

    return titulo, descricao, url, conteudo


# Função para processar as notícias e armazenar no banco de dados
def acessa_resultados_criador(canal, descricao_canal, tabela, assunto=None, buscar_noticias=False, criar_conteudo=False):
    if buscar_noticias:
        resultados = acessa_new_api(assunto=assunto)  # Exemplo de assunto

        # Chama o Gemini para avaliar quais notícias são relevantes
        curadoria = realizar_curadoria(canal=canal, descricao_canal=descricao_canal, noticias=resultados)
    else:
        resultados = None

        if not criar_conteudo:
            # Chama o Gemini para avaliar quais notícias são relevantes
            curadoria = realizar_curadoria_criativa(canal=canal, descricao_canal=descricao_canal, noticias=resultados)

        else:
            # Chama o Gemini para avaliar quais notícias são relevantes
            curadoria = realizar_curadoria_criativa_inventada(canal=canal, descricao_canal=descricao_canal, noticias=resultados)
    
    # Pega a data atual
    data_atual = data_tempo()
    
    if resultados:
        # Agora verificamos a resposta do Gemini e decidimos quais notícias inserir no banco
        for titulo, detalhes in resultados.items():
            if titulo in curadoria:  # Se o título estiver listado como relevante pelo Gemini
                titulo, descricao, url, conteudo = converte_dados(titulo, detalhes['description'], detalhes['url'], detalhes['content'])

                # Verifica se a notícia já existe no banco de dados
                sql = f"""SELECT * FROM youtube.{tabela} WHERE titulo = '{titulo}' and data_noticia <> '{data_atual.strftime("%Y-%m-%d")}'"""
                tabela_sql = conecta_pg(sql=sql)

                if len(tabela_sql) == 0:
                    # Insere no banco de dados se a notícia não estiver presente
                    sql_insert = f"""INSERT INTO youtube.{tabela}
                    (titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, texos_animacoes)
                    VALUES('{titulo}', '{descricao}', '{url}', '{conteudo}', 'relevante', '', '{data_atual.strftime("%Y-%m-%d")}', '', '', '', '', '', '', '', '', '', '', '')"""

                    conecta_pg_insert(sql=sql_insert)

    else:
        conteudos = converte_saida(texto=curadoria)

        # Simulação de conexão e execução de comandos SQL (usando funções como conecta_pg e conecta_pg_insert)
        for conteudo in conteudos:
            titulo = conteudo["title"]
            if titulo in curadoria:
                titulo, descricao, url, conteudo = converte_dados(titulo, conteudo['description'], conteudo['url'], conteudo['content'])

                # Verifica se a notícia já existe no banco de dados
                sql = f"""SELECT * FROM youtube.{tabela} WHERE titulo = '{titulo}' AND data_noticia <> '{data_atual.strftime("%Y-%m-%d")}'"""
                tabela_sql = conecta_pg(sql=sql)

                if len(tabela_sql) == 0:
                    sql_insert = f"""INSERT INTO youtube.{tabela}
                    (titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes)
                    VALUES('{titulo}', '{descricao}', '{url}', '{conteudo}', 'relevante', '', '{data_atual.strftime("%Y-%m-%d")}', '', '', '', '', '', '', '', '', '', '', '')"""
                    
                    conecta_pg_insert(sql=sql_insert)


if __name__ == "__main__":
    # Exemplo de uso
    # acessa_resultados(assunto="videoCOMPANY_NAME", canal="Frequência COMPANY_NAME", descricao_canal="""Frequência COMPANY_NAME é o seu ponto de encontro para tudo sobre o universo dos videoCOMPANY_NAME! Se você é apaixonado por jogos e quer ficar sempre por dentro das últimas notícias, lançamentos e análises, este é o lugar certo. Trazemos o que há de mais relevante e intrigante no mundo dos COMPANY_NAME, descomplicando o conteúdo e trazendo curiosidades exclusivas para os COMPANY_NAME mais exigentes.
    # Aperte o play e entre na nossa Frequência para explorar juntos o que há de mais emocionante e inovador na indústria dos jogos!""", tabela="frequencia_COMPANY_NAME", buscar_noticias=True)

    # Exemplo de uso
    # acessa_resultados(canal="Segredos e Sombras", descricao_canal="""
    # Exploramos os mistérios mais intrigantes e os segredos mais sombrios do mundo. De fenômenos inexplicáveis a conspirações surpreendentes, cada vídeo revela uma nova peça do quebra-cabeça. Junte-se a nós para descobrir o que está além do conhecido.
    # """, tabela="segredos_e_sombras")

    # Exemplo de uso
    acessa_resultados_criador(canal="Diário do Dinheiro", descricao_canal="""
    Seja bem-vindo ao Diário do Dinheiro, o canal que vai ajudar você a transformar pequenas quantias em grandes oportunidades! Descubra como investir com pouco dinheiro, construir uma renda passiva sólida e entender o mundo dos investimentos de forma descomplicada. Se você busca liberdade financeira e quer aprender sobre Tesouro Direto, ações, fundos imobiliários e muito mais, inscreva-se e comece hoje sua jornada rumo ao sucesso financeiro!
    """, tabela="diario_do_dinheiro")