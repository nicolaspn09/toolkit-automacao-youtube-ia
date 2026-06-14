import os
import psycopg2
from datetime import datetime, timedelta
from dotenv import load_dotenv, find_dotenv
from groq import Groq
import google.generativeai as genai
from langchain_groq import ChatGroq


# Busca a data atual
def data_tempo():
    data_atual = datetime.now()
    data_menos_60_dias = data_atual - timedelta(days=60)

    return data_atual, data_menos_60_dias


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
        stream=True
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
        # model = "llama-3.2-90b-vision-preview",
        model = "openai/gpt-oss-120b",
        # model="moonshotai/kimi-k2-instruct-0905",
        temperature=0,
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
        # model="moonshotai/kimi-k2-instruct-0905" #deepseek-r1-distill-llama-70b #moonshotai/kimi-k2-instruct-0905 #llama-3.3-70b-versatile
        model = "openai/gpt-oss-120b",
        )

    messages = [
        {"role": "system", "content": f"{system}"},
        {"role": "user", "content": f"{prompt}"},
    ]

    response = model.invoke(messages)

    return response.content


# Busca os dados na tabela
def acessa_resultados_curador(canal, descricao_canal, tabela):
    data_atual, data_menos_60 = data_tempo()

    sql = f"""select * from youtube.{tabela} where data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    noticias = {}

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
        noticias[titulo] = descricao

    # Busca as notícias antigas já utilizadas
    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date between '{data_menos_60.strftime("%Y-%m-%d")}' and '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql_utilizadas = conecta_pg(sql=sql)

    noticias_utilizadas = {}

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql_utilizadas:
        noticias_utilizadas[titulo] = descricao

    # system = f"""
    # Função do Agente: Curador de Conteúdo para o canal: {canal}
    # Tarefa: Você é responsável por selecionar uma notícia relevante e interessante sobre a descricação do canal: {descricao_canal}. A notícia deve ser atual, atrativa e alinhada ao propósito informativo do canal. Quero que a notícia seja interessante para garantir engajamento do público, mas deve ser alinhada ao propósito do canal.
    # Você deve usar a notícia como base para efetuar a curadoria do conteúdo, ele deve ser alinhado ao propósito do canal e atrair o público-alvo. Você deve observar a notícia para ela ser atemporal, para criarmos vídeos que independente da data, criem um valor para o espectador.
    # Não duplique a notícia, você deve verificar se elas são parecidas, se já foi utilizada anteriormente na coleção que vou te passar, escolha outra. Leve em consideração o nome das notícias também, evite colocar nomes repetivos.
    # Objetivo: A notícia deve ser de fácil compreensão e interessante para um público amplo, tanto casuais quanto mais dedicados.
    # Saída Esperada: Uma notícia selecionada que será usada para criar o conteúdo do vídeo informativo do canal, quero que você me retorne apenas o nome exato da notícia escolhida (que te passarei abaixo).
    # """

    # system = f"""
    # Você atua como um agente curador de conteúdo para o canal "{canal}", cuja descrição é:

    # "{descricao_canal}"

    # Sua tarefa é analisar uma lista de notícias e selecionar **apenas uma** que será usada como base para a criação de um novo vídeo informativo para o canal.

    # ### Diretrizes da Curadoria:
    # - A notícia escolhida deve ser:
    # - Alinhada com a **temática e estilo do canal**;
    # - Atraente e interessante para o público-alvo;
    # - Preferencialmente **atemporal** (relevante mesmo fora do contexto da semana);
    # - Com **potencial de engajamento**, curiosidade ou impacto emocional;
    # - **Fácil de entender**, inclusive por pessoas não especialistas.

    # - Evite:
    # - Notícias **repetidas ou semelhantes** às que já foram usadas (ver coleção);
    # - Títulos genéricos ou com baixa atratividade;
    # - Conteúdos datados demais (ex: “Evento tal ocorrerá em 2 dias”).

    # - Você deve selecionar apenas **uma notícia da lista enviada**, e ela **não pode estar na coleção das notícias já utilizadas nos últimos 60 dias**, nem ser muito parecida com elas (analise por similaridade de tema e título).

    # ---

    # ### Saída esperada:
    # Retorne **exclusivamente o título da notícia selecionada**, **sem explicações adicionais**.

    # Caso todas as notícias estejam repetidas ou semelhantes às já utilizadas, retorne:
    # "⚠️ Nenhuma notícia apropriada disponível."

    # """

    system = f"""
    Você atua como um Editor-Chefe e Curador de Conteúdo para o canal "{canal}", cuja descrição é:

    "{descricao_canal}"

    Sua tarefa é analisar uma lista de notícias recém-coletadas e selecionar APENAS UMA que será transformada em um mini-documentário.

    ### Diretrizes da Curadoria (Filtro de Ouro):
    - A notícia DEVE ter escala.
    - A notícia deve permitir a criação de um gancho hipotético "E SE...?" (What If) muito forte.
    - Não selecione notícias da lista de "já utilizadas nos últimos 60 dias".

    ### Saída Esperada (Formato JSON Estrito):
    Retorne a sua resposta EXCLUSIVAMENTE em formato JSON, contendo duas chaves:
    1. "titulo_escolhido": O título exato da notícia selecionada.
    2. "gancho_what_if": Uma sugestão de pergunta "E se...?" de 1 frase que será usada pelo roteirista para abrir o vídeo.

    - Você deve selecionar apenas **uma notícia da lista enviada**, e ela **não pode estar na coleção das notícias já utilizadas nos últimos 60 dias**, nem ser muito parecida com elas (analise por similaridade de tema e título).

    ---

    ### Saída esperada:
    Retorne **exclusivamente o título da notícia selecionada**, **sem explicações adicionais**.

    Caso todas as notícias estejam repetidas ou semelhantes às já utilizadas, retorne:
    "⚠️ Nenhuma notícia apropriada disponível."

    """

    prompt_groq = f"""
    Esses são os detalhes das notícias, separadas em título e descrição: {noticias};
    Essa é a coleção das notícias já utilizadas em um período de 60 dias: {noticias_utilizadas}.
    """

    # retorno_gemini = chamar_gemini(prompt=prompt)
    # retorno_gemini = chamar_groq(system=system, prompt=prompt_groq)
    retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

    if "</think>" in retorno_gemini:
        retorno_gemini_dividido = retorno_gemini.split("</think>")
        retorno_gemini = retorno_gemini_dividido[1]

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
        if titulo in retorno_gemini:
            sql_update = f"""update youtube.{tabela} set utilizado = 'Mais relevante' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}'"""

            conecta_pg_insert(sql=sql_update)

            break


if __name__ == "__main__":
    # Exemplo de uso
    # acessa_resultados(canal="Frequência COMPANY_NAME", descricao_canal="""Frequência COMPANY_NAME é o seu ponto de encontro para tudo sobre o universo dos videoCOMPANY_NAME! Se você é apaixonado por jogos e quer ficar sempre por dentro das últimas notícias, lançamentos e análises, este é o lugar certo. Trazemos o que há de mais relevante e intrigante no mundo dos COMPANY_NAME, descomplicando o conteúdo e trazendo curiosidades exclusivas para os COMPANY_NAME mais exigentes.
    # Aperte o play e entre na nossa Frequência para explorar juntos o que há de mais emocionante e inovador na indústria dos jogos!""", tabela="frequencia_COMPANY_NAME")

    # Exemplo de uso
    # acessa_resultados(canal="Segredos e Sombras", descricao_canal="""
    # Exploramos os mistérios mais intrigantes e os segredos mais sombrios do mundo. De fenômenos inexplicáveis a conspirações surpreendentes, cada vídeo revela uma nova peça do quebra-cabeça. Junte-se a nós para descobrir o que está além do conhecido.
    # """, tabela="segredos_e_sombras")

    # Exemplo de uso
    acessa_resultados_curador(canal="Diário do Dinheiro", descricao_canal="""
    Seja bem-vindo ao Diário do Dinheiro, o canal que vai ajudar você a transformar pequenas quantias em grandes oportunidades! Descubra como investir com pouco dinheiro, construir uma renda passiva sólida e entender o mundo dos investimentos de forma descomplicada. Se você busca liberdade financeira e quer aprender sobre Tesouro Direto, ações, fundos imobiliários e muito mais, inscreva-se e comece hoje sua jornada rumo ao sucesso financeiro!
    """, tabela="diario_do_dinheiro")