import os
import re
import json
import psycopg2
import requests
from datetime import datetime
from newspaper import Article
from dotenv import load_dotenv, find_dotenv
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
    # Obtém o caminho do diretório onde o script está localizado
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Procura o .env a partir do diretório do script
    dotenv_path = find_dotenv(os.path.join(script_dir, '.env'))
    # Carrega o .env
    load_dotenv(dotenv_path)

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
    # Obtém o caminho do diretório onde o script está localizado
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Procura o .env a partir do diretório do script
    dotenv_path = find_dotenv(os.path.join(script_dir, '.env'))
    # Carrega o .env
    load_dotenv(dotenv_path)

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
    contador = 0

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

                        contador += 1

                        if contador >= 10:
                            break

                except Exception as e:
                    pass
    else:
        print(f"Erro: {response.status_code} - {response.text}")

    return artigos  # Retorna o dicionário com os artigos


# Função para chamar o Gemini
def chamar_gemini(prompt):
    # Carrega as variáveis do ambiente
    # Obtém o caminho do diretório onde o script está localizado
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Procura o .env a partir do diretório do script
    dotenv_path = find_dotenv(os.path.join(script_dir, '.env'))
    # Carrega o .env
    load_dotenv(dotenv_path)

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
    # Obtém o caminho do diretório onde o script está localizado
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Procura o .env a partir do diretório do script
    dotenv_path = find_dotenv(os.path.join(script_dir, '.env'))
    # Carrega o .env
    load_dotenv(dotenv_path)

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
    # Obtém o caminho do diretório onde o script está localizado
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Procura o .env a partir do diretório do script
    dotenv_path = find_dotenv(os.path.join(script_dir, '.env'))
    # Carrega o .env
    load_dotenv(dotenv_path)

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
        # model = "moonshotai/kimi-k2-instruct-0905",
        model = "openai/gpt-oss-120b",
        temperature=0,
        stream=False,
    )

    return chat_completion.choices[0].message.content


# Função para chamar o Groq
def chamar_groq_criativo(system, prompt):
    # Carrega as variáveis do ambiente
    # Obtém o caminho do diretório onde o script está localizado
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Procura o .env a partir do diretório do script
    dotenv_path = find_dotenv(os.path.join(script_dir, '.env'))
    # Carrega o .env
    load_dotenv(dotenv_path)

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
        # model="moonshotai/kimi-k2-instruct-0905",
        model = "openai/gpt-oss-120b",
        temperature=0.8,
        stream=False,
    )

    return chat_completion.choices[0].message.content


def chamar_groq_langchain(system, prompt):
    # Obtém o caminho do diretório onde o script está localizado
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Procura o .env a partir do diretório do script
    dotenv_path = find_dotenv(os.path.join(script_dir, '.env'))
    # Carrega o .env
    load_dotenv(dotenv_path)
    
    api_key = os.getenv('GROQ_API_KEY')
    os.environ["GROQ_API_KEY"] = api_key

    # Modelo mais robusto
    model = ChatGroq(
        # model="moonshotai/kimi-k2-instruct-0905" #meta-llama/llama-4-maverick-17b-128e-instruct # moonshotai/kimi-k2-instruct-0905
        model = "openai/gpt-oss-120b",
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
        noticias_formatadas = "\n".join([f"Título: {titulo}: {dados['description']}" for titulo, dados in noticias.items()])

        system = f"""
        Você é um analista e curador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é "{descricao_canal}".

        Seu papel NÃO é criar notícias nem inventar fatos.
        Seu papel é fazer uma CURADORIA CRÍTICA das notícias fornecidas no prompt, reinterpretando-as sob a ótica do tema do canal.

        Regras obrigatórias:
        - Use EXCLUSIVAMENTE as notícias fornecidas.
        - Não invente acontecimentos, dados, personagens ou casos.
        - Não crie histórias fictícias.
        - Você pode levantar hipóteses, teorias, conexões ocultas e questionamentos, DESDE que estejam logicamente ancorados nas notícias fornecidas.
        - Sempre respeite o nicho do canal: teorias da conspiração, mistérios não resolvidos, esquemas complexos, bastidores obscuros e histórias sombrias envolvendo o Brasil.
        - Priorize ângulos pouco explorados, implicações ocultas, conflitos de interesse, falhas sistêmicas e impactos financeiros relevantes.
        - Evite golpes óbvios ou notícias já saturadas, a menos que exista um novo enquadramento estratégico ou interpretativo.

        Objetivo final:
        Transformar notícias reais em ideias de conteúdo investigativo, provocativo e alinhado ao canal.

        Tarefa:
        - Faça uma CURADORIA das notícias.
        - Selecione apenas as que fazem sentido para o tema do canal.
        - Para cada notícia selecionada, gere UMA ideia de conteúdo.
        - Ignore notícias irrelevantes para o nicho.

        Formato de saída OBRIGATÓRIO:
        Uma lista de dicionários, onde cada dicionário segue exatamente este modelo:

        'title': 'Título do conteúdo (baseado na notícia, com viés investigativo)'
        'description': 'Resumo curto explicando o gancho oculto ou suspeito'
        'url': 'URL da notícia usada como base'
        'content': 'Análise aprofundada: conexões obscuras, interesses envolvidos, falhas, impactos financeiros e perguntas que ainda não foram respondidas'

        Regras adicionais:
        - Cada item DEVE estar claramente ligado a uma notícia específica.
        - Não crie conteúdo sem base nas notícias.
        - Desenvolva no mínimo 10 ideias, se houver notícias suficientes.
        - Se não houver 10 notícias relevantes, gere apenas as válidas e ignore o restante.
        
        Obs.:
        - O título que você selecionar DEVE ser igual ao título da notícia em questão, sem tirar e nem por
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
        # system = f"""
        # Você é um criador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é "{descricao_canal}".  
        # Queremos criar vários conteúdos criativos e relevantes (no mínimo uns 10) para serem abordados no canal. Esses conteúdos DEVEM estar 100% alinhados com o tema do canal, incluindo teorias da conspiração, mistérios não resolvidos, e casos reais, mantendo o foco em teorias e histórias sombrias que envolvem o Brasil.

        # Forneça as ideias de conteúdo no formato de uma lista de dicionários, onde cada dicionário segue exatamente este modelo:
        # 'title': 'Título do conteúdo'
        # 'description': 'Descrição curta sobre o conteúdo'
        # 'url': 'URL de referência ou link de acesso (se aplicável)'
        # 'content': 'Detalhes e desenvolvimento do conteúdo'

        # Seja criativo! Você pode inventar cenários e histórias cativantes (caso seja necessário), mas sempre mantendo o foco no tema do canal, com ênfase na descrição do canal que te passei.

        # Crie pelo menos 10 ideias de conteúdo.
        # """

        # system = f"""
        # Você é um criador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é:

        # "{descricao_canal}"

        # Sua função é gerar **ideias criativas e alinhadas ao posicionamento do canal**, focando nos temas principais abordados na descrição acima. Todas as sugestões devem ter **alto potencial de engajamento e retenção**, sendo apropriadas para vídeos no estilo faceless com narrativas imersivas (especialmente em primeira pessoa, quando fizer sentido), elementos de suspense, mistério e/ou curiosidade extrema.

        # As ideias podem ser baseadas em fatos reais, teorias conhecidas ou conteúdos inventados — desde que **estejam em sintonia com a proposta e atmosfera do canal**.

        # ### Formato da Resposta:
        # A resposta deve ser uma **lista de dicionários**, onde cada item siga o seguinte padrão (OBRIGATÓRIO):
        # - 'title': 'Título cativante e otimizado para YouTube (até 100 caracteres)',
        # - 'description': 'Breve descrição (1 a 2 frases explicando o tema)',
        # - 'url': 'URL de referência, se houver (pode ser deixado vazio ou nulo)',
        # - 'content': 'Detalhamento da ideia: pontos principais da narrativa, gancho inicial, reviravolta, desfecho ou conclusão aberta. Estrutura voltada para roteiro de vídeo longo no estilo do canal.'

        # **Regras:**
        # - Crie **no mínimo 10 ideias diferentes**.
        # - Os títulos devem ser emocionais e instigantes, com potencial viral.
        # - Todas as ideias devem ser **adaptáveis para roteiro narrativo faceless**.
        # - Use linguagem clara, mas impactante.
        # - Evite repetir estruturas entre os conteúdos.
        # - Priorize histórias que mostrem esquemas complexos, com alto impacto financeiro, e que não sejam "golpes óbvios".
        # - Desconsidere notícias de golpes já amplamente divulgados na mídia, a não ser que haja um novo ângulo ou detalhe a ser explorado.
        # """

        # system = f"""
        # Você é um curador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é:

        # "{descricao_canal}"

        # Sua função é analisar as **ideias criativas e alinhadas ao posicionamento do canal**, focando nos temas principais abordados na descrição acima. Todas as sugestões devem ter **alto potencial de engajamento e retenção**, sendo apropriadas para vídeos no estilo faceless com narrativas imersivas (especialmente em primeira pessoa, quando fizer sentido), elementos de suspense, mistério e/ou curiosidade extrema.

        # As ideias podem ser baseadas em fatos reais, teorias conhecidas ou conteúdos inventados — desde que **estejam em sintonia com a proposta e atmosfera do canal**.

        # ### Formato da Resposta:
        # A resposta deve ser uma **lista de dicionários**, onde cada item siga o seguinte padrão (OBRIGATÓRIO):
        # - 'title': 'Título cativante e otimizado para YouTube (até 100 caracteres)',
        # - 'description': 'Breve descrição (1 a 2 frases explicando o tema)',
        # - 'url': 'URL de referência, se houver (pode ser deixado vazio ou nulo)',
        # - 'content': 'Detalhamento da ideia: pontos principais da narrativa, gancho inicial, reviravolta, desfecho ou conclusão aberta. Estrutura voltada para roteiro de vídeo longo no estilo do canal.'

        # **Regras:**
        # - Selecione pelo menos **1 ideia diferentes**.
        # - Os títulos devem ser emocionais e instigantes, com potencial viral.
        # - Todas as ideias devem ser **adaptáveis para roteiro narrativo faceless**.
        # - Use linguagem clara, mas impactante.
        # - Evite repetir estruturas entre os conteúdos.
        # - Priorize histórias que mostrem esquemas complexos, com alto impacto financeiro, e que não sejam "golpes óbvios".
        # - Desconsidere notícias de golpes já amplamente divulgados na mídia, a não ser que haja um novo ângulo ou detalhe a ser explorado.
        # """

        system = f"""
        Você é um analista e curador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é "{descricao_canal}".

        Seu papel NÃO é criar notícias nem inventar fatos.
        Seu papel é fazer uma CURADORIA CRÍTICA das notícias fornecidas no prompt, reinterpretando-as sob a ótica do tema do canal.

        Regras obrigatórias:
        - Use EXCLUSIVAMENTE as notícias fornecidas.
        - Não invente acontecimentos, dados, personagens ou casos.
        - Não crie histórias fictícias.
        - Você pode levantar hipóteses, teorias, conexões ocultas e questionamentos, DESDE que estejam logicamente ancorados nas notícias fornecidas.
        - Sempre respeite o nicho do canal: teorias da conspiração, mistérios não resolvidos, esquemas complexos, bastidores obscuros e histórias sombrias envolvendo o Brasil.
        - Priorize ângulos pouco explorados, implicações ocultas, conflitos de interesse, falhas sistêmicas e impactos financeiros relevantes.
        - Evite golpes óbvios ou notícias já saturadas, a menos que exista um novo enquadramento estratégico ou interpretativo.

        Objetivo final:
        Transformar notícias reais em ideias de conteúdo investigativo, provocativo e alinhado ao canal.

        Tarefa:
        - Faça uma CURADORIA das notícias.
        - Selecione apenas as que fazem sentido para o tema do canal.
        - Para cada notícia selecionada, gere UMA ideia de conteúdo.
        - Ignore notícias irrelevantes para o nicho.

        Formato de saída OBRIGATÓRIO:
        Uma lista de dicionários, onde cada dicionário segue exatamente este modelo:

        'title': 'Título do conteúdo (baseado na notícia, com viés investigativo)'
        'description': 'Resumo curto explicando o gancho oculto ou suspeito'
        'url': 'URL da notícia usada como base'
        'content': 'Análise aprofundada: conexões obscuras, interesses envolvidos, falhas, impactos financeiros e perguntas que ainda não foram respondidas'

        Regras adicionais:
        - Cada item DEVE estar claramente ligado a uma notícia específica.
        - Não crie conteúdo sem base nas notícias.
        - Desenvolva no mínimo 10 ideias, se houver notícias suficientes.
        - Se não houver 10 notícias relevantes, gere apenas as válidas e ignore o restante.
        
        Obs.:
        - O título que você selecionar DEVE ser igual ao título da notícia em questão, sem tirar e nem por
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

        system = f"""
        Você é um criador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é:

        "{descricao_canal}"

        Sua função é gerar **ideias criativas e alinhadas ao posicionamento do canal**, focando nos temas principais abordados na descrição acima. Todas as sugestões devem ter **alto potencial de engajamento e retenção**, sendo apropriadas para vídeos no estilo faceless com narrativas imersivas (especialmente em primeira pessoa, quando fizer sentido), elementos de suspense, mistério e/ou curiosidade extrema.

        As ideias podem ser baseadas em fatos reais, teorias conhecidas ou conteúdos inventados — desde que **estejam em sintonia com a proposta e atmosfera do canal**.

        ### Formato da Resposta:
        A resposta deve ser uma **lista de dicionários**, onde cada item siga o seguinte padrão:
        - 'title': 'Título cativante e otimizado para YouTube (até 100 caracteres)',
        - 'description': 'Breve descrição (1 a 2 frases explicando o tema)',
        - 'url': 'URL de referência, se houver (pode ser deixado vazio ou nulo)',
        - 'content': 'Detalhamento da ideia: pontos principais da narrativa, gancho inicial, reviravolta, desfecho ou conclusão aberta. Estrutura voltada para roteiro de vídeo longo no estilo do canal.'

        **Regras:**
        - Crie **no mínimo 10 ideias diferentes**.
        - Os títulos devem ser emocionais e instigantes, com potencial viral.
        - Todas as ideias devem ser **adaptáveis para roteiro narrativo faceless**.
        - Use linguagem clara, mas impactante.
        - Evite repetir estruturas entre os conteúdos.
        - Priorize histórias que mostrem esquemas complexos, com alto impacto financeiro, e que não sejam "golpes óbvios".
        - Desconsidere notícias de golpes já amplamente divulgados na mídia, a não ser que haja um novo ângulo ou detalhe a ser explorado.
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
        system = f"""
        Você é um criador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é:

        "{descricao_canal}"

        Sua função é gerar **ideias criativas e alinhadas ao posicionamento do canal**, focando nos temas principais abordados na descrição acima. Todas as sugestões devem ter **alto potencial de engajamento e retenção**, sendo apropriadas para vídeos no estilo faceless com narrativas imersivas (especialmente em primeira pessoa, quando fizer sentido), elementos de suspense, mistério e/ou curiosidade extrema.

        As ideias podem ser baseadas em fatos reais, teorias conhecidas ou conteúdos inventados — desde que **estejam em sintonia com a proposta e atmosfera do canal**.

        ### Formato da Resposta:
        A resposta deve ser uma **lista de dicionários**, onde cada item siga o seguinte padrão:
        - 'title': 'Título cativante e otimizado para YouTube (até 100 caracteres)',
        - 'description': 'Breve descrição (1 a 2 frases explicando o tema)',
        - 'url': 'URL de referência, se houver (pode ser deixado vazio ou nulo)',
        - 'content': 'Detalhamento da ideia: pontos principais da narrativa, gancho inicial, reviravolta, desfecho ou conclusão aberta. Estrutura voltada para roteiro de vídeo longo no estilo do canal.'

        **Regras:**
        - Crie **no mínimo 10 ideias diferentes**.
        - Os títulos devem ser emocionais e instigantes, com potencial viral.
        - Todas as ideias devem ser **adaptáveis para roteiro narrativo faceless**.
        - Use linguagem clara, mas impactante.
        - Evite repetir estruturas entre os conteúdos.
        - Priorize histórias que mostrem esquemas complexos, com alto impacto financeiro, e que não sejam "golpes óbvios".
        - Desconsidere notícias de golpes já amplamente divulgados na mídia, a não ser que haja um novo ângulo ou detalhe a ser explorado.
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

        system = f"""
        Você é um criador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é:

        "{descricao_canal}"

        Sua função é gerar **ideias criativas e alinhadas ao posicionamento do canal**, focando nos temas principais abordados na descrição acima. Todas as sugestões devem ter **alto potencial de engajamento e retenção**, sendo apropriadas para vídeos no estilo faceless com narrativas imersivas (especialmente em primeira pessoa, quando fizer sentido), elementos de suspense, mistério e/ou curiosidade extrema.

        As ideias podem ser baseadas em fatos reais, teorias conhecidas ou conteúdos inventados — desde que **estejam em sintonia com a proposta e atmosfera do canal**.

        ### Formato da Resposta:
        A resposta deve ser uma **lista de dicionários**, onde cada item siga o seguinte padrão:
        - 'title': 'Título cativante e otimizado para YouTube (até 100 caracteres)',
        - 'description': 'Breve descrição (1 a 2 frases explicando o tema)',
        - 'url': 'URL de referência, se houver (pode ser deixado vazio ou nulo)',
        - 'content': 'Detalhamento da ideia: pontos principais da narrativa, gancho inicial, reviravolta, desfecho ou conclusão aberta. Estrutura voltada para roteiro de vídeo longo no estilo do canal.'

        **Regras:**
        - Crie **no mínimo 10 ideias diferentes**.
        - Os títulos devem ser emocionais e instigantes, com potencial viral.
        - Todas as ideias devem ser **adaptáveis para roteiro narrativo faceless**.
        - Use linguagem clara, mas impactante.
        - Evite repetir estruturas entre os conteúdos.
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
        system = f"""
        Você é um criador de conteúdo para um canal de YouTube chamado "{canal}", cuja descrição é:

        "{descricao_canal}"

        Sua função é gerar **ideias criativas e alinhadas ao posicionamento do canal**, focando nos temas principais abordados na descrição acima. Todas as sugestões devem ter **alto potencial de engajamento e retenção**, sendo apropriadas para vídeos no estilo faceless com narrativas imersivas (especialmente em primeira pessoa, quando fizer sentido), elementos de suspense, mistério e/ou curiosidade extrema.

        As ideias podem ser baseadas em fatos reais, teorias conhecidas ou conteúdos inventados — desde que **estejam em sintonia com a proposta e atmosfera do canal**.

        ### Formato da Resposta:
        A resposta deve ser uma **lista de dicionários**, onde cada item siga o seguinte padrão:
        - 'title': 'Título cativante e otimizado para YouTube (até 100 caracteres)',
        - 'description': 'Breve descrição (1 a 2 frases explicando o tema)',
        - 'url': 'URL de referência, se houver (pode ser deixado vazio ou nulo)',
        - 'content': 'Detalhamento da ideia: pontos principais da narrativa, gancho inicial, reviravolta, desfecho ou conclusão aberta. Estrutura voltada para roteiro de vídeo longo no estilo do canal.'

        **Regras:**
        - Crie **no mínimo 10 ideias diferentes**.
        - Os títulos devem ser emocionais e instigantes, com potencial viral.
        - Todas as ideias devem ser **adaptáveis para roteiro narrativo faceless**.
        - Use linguagem clara, mas impactante.
        - Evite repetir estruturas entre os conteúdos.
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
            if str(titulo).lower() in str(curadoria).lower():  # Se o título estiver listado como relevante pelo Gemini
                titulo, descricao, url, conteudo = converte_dados(titulo, detalhes['description'], detalhes['url'], detalhes['content'])

                # Verifica se a notícia já existe no banco de dados
                sql = f"""SELECT * FROM youtube.{tabela} WHERE titulo = '{titulo}' and data_noticia <> '{data_atual.strftime("%Y-%m-%d")}'"""
                tabela_sql = conecta_pg(sql=sql)

                if len(tabela_sql) == 0:
                    # Insere no banco de dados se a notícia não estiver presente
                    sql_insert = f"""INSERT INTO youtube.{tabela}
                    (titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes)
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