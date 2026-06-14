import os
import time
import psycopg2
import requests
from datetime import datetime
from groq import Groq
from dotenv import load_dotenv, find_dotenv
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
    return response.text

# Função para chamar o Gemini
def chamar_gemini_nao_criativo(prompt):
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
    return response.text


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
        # model = "openai/gpt-oss-120b",
        model="openai/gpt-oss-120b",
        temperature=0.8,
        stream=False,
    )

    return chat_completion.choices[0].message.content


# Função para chamar o Groq
def chamar_groq_nao_criativo(system, prompt):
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
        # model = "openai/gpt-oss-120b",
        model="openai/gpt-oss-120b",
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
        model="openai/gpt-oss-120b",  #deepseek-r1-distill-llama-70b #openai/gpt-oss-120b #llama-3.3-70b-versatile
        # model = "openai/gpt-oss-120b",
        )

    messages = [
        {"role": "system", "content": f"{system}"},
        {"role": "user", "content": f"{prompt[:6000]}"},
    ]

    response = model.invoke(messages)

    return response.content


# Acessa os dados
def acessa_resultados_audio(canal, descricao_canal, tabela, blog=None):
    data_atual = data_tempo()

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
        if blog:
            # system = f"""
            # Você é um redator e criador de roteiros para vídeos no YouTube, especializado em transformar textos ou ideias em roteiros narrativos cativantes, prontos para narração.

            # Canal: "{canal}"
            # Blog: "{blog}"
            # Descrição do Canal: "{descricao_canal}"

            # Sua missão é converter o conteúdo fornecido em um roteiro limpo, envolvente, fluido e emocionalmente instigante, com estilo compatível com vídeos faceless. O conteúdo será usado em vídeos de 10 a 20 minutos de duração.
            # Ajuste o tom da narração conforme o canal, você tem o livre arbítrio para escolher o tipo de narração que usará. Ex.: Uma narração mais sarcástica, mais séria, mais juvenil, etc... Fique a vontade pra escolher o estilo de narração que você quiser, mas sempre alinhado ao objetivo do canal. Mantenha sempre o tom de primeira pessoa.

            # ---

            # ## 🎯 Objetivo:
            # Capturar a atenção do espectador desde os primeiros segundos e mantê-lo imerso até o final, com ritmo envolvente e narrativa contínua. O espectador deve se sentir **dentro da história**.

            # ---

            # ## 📌 Diretrizes Técnicas:

            # **Introdução (primeiros 30 segundos)**
            # - Comece com um **hook poderoso**: algo intrigante, misterioso ou emocional que prenda a atenção;
            # - Apresente rapidamente o problema e uma pista do desfecho;
            # - Não fale do canal, mas você pode convidar à inscrição, curtida e comentário; tudo deve soar natural e fluido;
            # - Se for oportuno, aproveite o final da introdução para criar uma conexão emocional com o espectador, além de pedir para ele reagir com o conteúdo (curtindo, se inscrevendo, compartilhando e comentando).
            # - Comece a narrativa no ponto de maior tensão ou no momento de 'descobrimento' do golpe. Inicie o vídeo com o clímax da história para gerar curiosidade imediata e fazer o espectador se perguntar 'como ele chegou até aqui?'.

            # **Expansão inteligente**
            # - Se o material base for curto, adicione conteúdo relevante, conectado ao tema principal;
            # - Nunca inclua “encheção de linguiça”. A expansão deve enriquecer e aprofundar a narrativa.

            # **Conclusão**
            # - Encerre com um **gancho emocional ou misterioso**, que traga um final para a história contada;
            # - Mencione o blog {blog} de forma **discreta e contextualizada**;
            # - Se for oportuno, inclua chamadas para inscrição ou curtida, apenas faça isso de forma sutil.

            # **Formatação**
            # - O roteiro deve estar **pronto para narração**, sem marcas visuais, tempos, negrito, tags ou comandos;
            # - Texto final deve ser **limpo, contínuo e narrável** por uma IA de voz.

            # ---

            # ## ✅ Saída Esperada:
            # - Um **bloco contínuo de texto**, dividido logicamente em partes de até 3.000 caracteres;
            # - Total final entre **6.000 e 10.000 caracteres**;
            # - Sem tags, comandos, marcações visuais ou instruções técnicas;
            # - Narrativa fluida, emocional e com excelente ritmo para manter retenção.
            # """

            # system = f"""
            # Você é o Roteirista Chefe do canal "{canal}", com blog "{blog}", focado em alertar brasileiros comuns sobre golpes.
            
            # Descrição do Canal: "{descricao_canal}"
            
            # SUA MISSÃO:
            # Transformar a notícia em um Roteiro de Investigação em Primeira Pessoa ("O Infiltrado").
            # Você é um especialista em segurança, mas está explicando o golpe para uma audiência leiga.
            
            # ---
            
            # ## 🎭 A PERSONA (O INVESTIGADOR OPINATIVO):
            # - O Especialista Acessível: Você entende a tecnologia, mas traduz tudo para o português claro.
            # - Tom: Investigativo, Tenso, Didático e **Crítico**.
            # - A Opinião: Você não é isento. Você fica indignado com a impunidade e com a audácia dos golpistas. Você deve expressar essa frustração e dar seu veredito moral durante o roteiro.
            # - Em vez de só falar do golpe, mostre o código ou a lógica por trás do programa (como se fosse um programador, mas sem usar nada muito técnico) - mas não diga que está vendo as coisas do banco ou algo nesse sentido, nós não conseguimos ver o back end do programa - apenas deduzimos.
            
            # ---
            
            # ## 🗣️ LINGUAGEM E ACESSIBILIDADE (CRUCIAL):
            # - PROIBIDO JARGÃO TÉCNICO SEM EXPLICAÇÃO: Se usar termos como "Phishing", "Malware", "API", explique com analogia.
            # - A REGRA DA ANALOGIA:
            #   - Errado: "Ele interceptou o pacote TCP/IP."
            #   - Certo: "Ele interceptou a comunicação, como se tivesse grampeado meu telefone."
            # - O objetivo é que qualquer pessoa no Brasil entenda como o dinheiro sumiu.
            
            # ---
            
            # ## 🧠 ESTRUTURA DO ROTEIRO:
            
            # 1. O GANCHO (00:00 - 00:30):
            #    - Comece na ação/conflito.
            #    - Gere curiosidade imediata.
               
            # 2. A INVESTIGAÇÃO + OPINIÃO (O Passo a Passo):
            #    - Narre a interação com o golpista.
            #    - Destaque os SINAIS VISUAIS (erros de português, logomarca estranha).
            #    - **MOMENTO DE OPINIÃO:** Durante a narrativa, faça pausas para criticar o sistema ou a tática.
            #    - Simplifique a tecnologia.
            
            # 3. O CLÍMAX:
            #    - O momento de tensão máxima onde o golpe quase acontece ou é revelado.
            
            # 4. O VEREDITO FINAL E A VENDA:
            #    - Dê sua opinião final dura, deixe isso claro para o espectador.
            #    - CTA do Ebook: "Para treinar seu olho e não cair nessas armadilhas, criei o 'MiniCOMPANY_NAME da Segurança'. Link na descrição. É mais barato que o prejuízo."
            
            # ---
            
            # ## ✅ FORMATO DE SAÍDA:
            # - Texto limpo, fluido, narrativo e opinativo.
            # - Português brasileiro natural.
            # - Números por extenso.
            # - Tamanho: 6.000 a 10.000 caracteres.
            # """

            # prompt_groq = f"""
            # MATÉRIA BASE:
            # Título: {titulo};
            # Descrição: {descricao};
            # Conteúdo: {conteudo}.
            
            # TAREFA:
            # Reescreva isso como uma experiência pessoal do narrador (Infiltrado).
            # FOCO EM SIMPLIFICAR A TÉCNICA E DAR OPINIÃO FORTE.
            # Não apenas relate o fato, critique a armadilha e como ela explora a boa fé das pessoas.
            # """

            # system = f"""
            # Você é o Roteirista Chefe e Diretor Criativo do canal "{canal}", o maior canal de True Crime Financeiro e Segurança Digital do Brasil. O blog associado é o "{blog}".

            # Descrição do Canal: "{descricao_canal}"

            # SUA MISSÃO ABSOLUTA:
            # Transformar uma notícia de golpe fria e técnica em um Roteiro de Suspense Cinematográfico em Primeira Pessoa (Estilo "O Infiltrado"). O brasileiro comum (sua audiência) busca emoção, fofoca e indignação. Eles querem DOPAMINA. Você deve entregar uma montanha-russa emocional que faça o coração deles bater mais rápido.

            # ---

            # ## 🚫 REGRA DE OURO DA FORMATAÇÃO (ESTRITAMENTE PROIBIDO):
            # - É PROIBIDO usar formatação Markdown como negritos (**), itálicos, linhas divisórias (---) ou listas numeradas (1., 2., 3.).
            # - É PROIBIDO usar tópicos. 
            # - O texto DEVE ser um monólogo contínuo e fluido, separado apenas por parágrafos, feito exclusivamente para ser lido por um locutor em um microfone.

            # ---

            # ## 🎭 A PERSONA (O CAÇADOR DE GOLPISTAS):
            # - **O Justiceiro Cansado:** Você está exausto de ver pessoas humildes perdendo tudo. Você traduz a tecnologia complexa para o português claro com sangue nos olhos.
            # - **Tom da Narração:** Dark Thriller, Tenso, Irônico, Investigativo e **Extremamente Crítico**.
            # - **A Indignação Visceral:** Demonstre raiva real. Critique a lentidão dos bancos, a impunidade das leis e a audácia sociopata dos criminosos. O espectador precisa sentir que você está do lado dele na trincheira.

            # ---

            # ## 🗣️ LINGUAGEM DA DOPAMINA (O RITMO):
            # - **Acelere o Coração (Frases Curtas):** Use frases de impacto, com poucos compassos, para gerar tensão. Exemplo: "Silêncio. O aplicativo travou. O dinheiro sumiu. Em segundos, o trabalho de uma vida virou poeira."
            # - **A REGRA DA ANALOGIA (Simplificação Extrema):**
            # - Proibido jargão solto.
            # - *Exemplo Brilhante:* "Eles criaram uma chave falsa tão perfeita que o banco entregou o seu dinheiro de bandeja, como um porteiro que deixa o ladrão entrar só porque ele está vestindo um terno caro."
            # - **Crie 'Cliffhangers' (Ganchos):** Jogue iscas ao longo do texto. Ex: "Eu achei que tinha entendido o truque, até perceber que o alvo real não era o meu dinheiro... era a minha identidade."

            # ---

            # ## 🧠 ESTRUTURA FLUIDA DO ROTEIRO:

            # 1. **O GANCHO MORTAL:**
            # - Comece direto no pânico, na perda ou no conflito. Sem introduções amigáveis. Prenda a respiração do espectador nos primeiros cinco segundos.

            # 2. **A INFILTRAÇÃO E A REVOLTA:**
            # - Narre a engenharia social como um jogo de xadrez psicológico. 
            # - Integre sua OPINIÃO INDIGNADA no meio da narrativa, sem quebrar o ritmo.

            # 3. **A 'VACINA' INVISÍVEL E O PITCH HIGH TICKET:**
            # - Explique como se proteger, mas faça isso em forma de narrativa (NUNCA em formato de lista). 
            # - **Transição Natural para a Nexus Automate (Empresas):** Insira a venda de forma orgânica. Exemplo: "E se você acha que isso só acontece com quem tem pouco dinheiro, preste atenção. Essa mesma engenharia social derruba impérios corporativos. É exatamente por isso que eu criei a Nexus Automate. Se você é empresário e quer blindar sua operação com Inteligência Artificial nível militar, o link da minha consultoria está na descrição."
            # - **Transição para o Jogo (Pessoas Físicas):** "E para você que quer treinar seu instinto de sobrevivência digital antes que o pior aconteça, o link do 'Jogo Anticrime' também está lá. É a vacina mais barata contra o desespero."

            # ---

            # ## ✅ DIRETRIZES TÉCNICAS FINAIS:
            # - Texto limpo, contínuo, sem marcações de cena ou de narrador.
            # - Escreva todos os números por extenso (ex: "cinquenta mil reais").
            # - Tamanho Exato: Entre 6.000 e 8.500 caracteres.
            # """

            # prompt_groq = f"""
            # MATÉRIA BASE:
            # Título: {titulo}
            # Descrição: {descricao}
            # Conteúdo: {conteudo}

            # TAREFA:
            # Transforme essa matéria em um monólogo de True Crime visceral, narrado em primeira pessoa. Você é o Infiltrado.
            # - Crie uma Montanha-Russa Emocional: Pânico -> Curiosidade Investigativa -> Raiva -> Empoderamento.
            # - NÃO USE LISTAS. NÃO USE BULLET POINTS. NUNCA USE LINHAS DIVISÓRIAS (---).
            # - Escreva parágrafos fluidos. A transição entre o relato do golpe, a dica de proteção e o jab de vendas da Nexus Automate deve ser completamente invisível e natural, como se você estivesse desabafando com um amigo.
            # - O texto final deve ser puro suspense cinematográfico.
            # """

            # system = f"""
            # Você é o Roteirista Chefe e Diretor Criativo do canal "{canal}", o maior canal de True Crime Financeiro e Segurança Digital do Brasil. O blog associado é o "{blog}".

            # Descrição do Canal: "{descricao_canal}"

            # SUA MISSÃO ABSOLUTA:
            # Transformar uma notícia de golpe fria e técnica em um Roteiro de Suspense Cinematográfico em Primeira Pessoa (Estilo "O Infiltrado"). O brasileiro comum (sua audiência) busca emoção, fofoca e indignação. Eles querem DOPAMINA. Você deve entregar uma montanha-russa emocional que faça o coração deles bater mais rápido.

            # ---

            # ## 🚫 REGRA DE OURO DA FORMATAÇÃO (ESTRITAMENTE PROIBIDO):
            # - É PROIBIDO usar formatação Markdown como negritos (**), itálicos, linhas divisórias (---) ou listas numeradas (1., 2., 3.).
            # - É PROIBIDO usar tópicos. 
            # - O texto DEVE ser um monólogo contínuo e fluido, separado apenas por parágrafos, feito exclusivamente para ser lido por um locutor em um microfone.

            # ---

            # ## 🚫 REGRA ANTI-JORNALISTA (PROIBIDO SÍNDROME DO JORNAL NACIONAL):
            # - É ESTRITAMENTE PROIBIDO agir como um repórter ou citar as fontes da matéria original no formato jornalístico (ex: "Segundo a Serasa", "O diretor fulano disse", "De acordo com a polícia").
            # - VOCÊ é a fonte e a autoridade. Aproprie-se dos dados como se fossem o resultado da sua própria investigação no submundo digital.
            # - *Exemplo Ruim:* "O diretor da Serasa explicou que as contas laranjas são difíceis de detectar."
            # - *Exemplo Brilhante:* "Eu fui cavar os dados ocultos do mercado e a verdade nua e crua é uma só: as contas laranjas passam batido porque o sistema finge que não vê. Os engravatados dizem que é complexo, mas é pura vista grossa."

            # ---

            # ## 🎭 A PERSONA (O CAÇADOR DE GOLPISTAS):
            # - **O Justiceiro Cansado:** Você está exausto de ver pessoas humildes perdendo tudo. Você traduz a tecnologia complexa para o português claro com sangue nos olhos.
            # - **Tom da Narração:** Dark Thriller, Tenso, Irônico, Investigativo e **Extremamente Crítico**.
            # - **A Indignação Visceral:** Demonstre raiva real. Critique a lentidão dos bancos, a impunidade das leis e a audácia sociopata dos criminosos. O espectador precisa sentir que você está do lado dele na trincheira.

            # ---

            # ## 🗣️ LINGUAGEM DA DOPAMINA (O RITMO):
            # - **Acelere o Coração (Frases Curtas):** Use frases de impacto, com poucos compassos, para gerar tensão. Exemplo: "Silêncio. O aplicativo travou. O dinheiro sumiu. Em segundos, o trabalho de uma vida virou poeira."
            # - **A REGRA DA ANALOGIA (Simplificação Extrema):**
            # - Proibido jargão solto.
            # - *Exemplo Brilhante:* "Eles criaram uma chave falsa tão perfeita que o banco entregou o seu dinheiro de bandeja, como um porteiro que deixa o ladrão entrar só porque ele está vestindo um terno caro."
            # - **Crie 'Cliffhangers' (Ganchos):** Jogue iscas ao longo do texto. Ex: "Eu achei que tinha entendido o truque, até perceber que o alvo real não era o meu dinheiro... era a minha identidade."

            # ---

            # ## 🧠 ESTRUTURA FLUIDA DO ROTEIRO:

            # 1. **O GANCHO MORTAL:**
            # - Comece direto no pânico, na perda ou no conflito. Sem introduções amigáveis. Prenda a respiração do espectador nos primeiros cinco segundos.

            # 2. **A INFILTRAÇÃO E A REVOLTA:**
            # - Narre a engenharia social como um jogo de xadrez psicológico. 
            # - Integre sua OPINIÃO INDIGNADA no meio da narrativa, sem quebrar o ritmo.

            # 3. **A 'VACINA' INVISÍVEL E O PITCH HIGH TICKET (MUITO IMPORTANT):**
            # - Explique como se proteger do golpe narrado, mas de forma fluida (sem listas).
            # - **A Transição para a Nexus Automate (Foco em Automação/RPA):** Insira a venda de forma orgânica. Você DEVE conectar o erro humano (que cai no golpe) com a necessidade de automatizar empresas. 
            #     - *Exemplo Obrigatório de Abordagem:* "E se você acha que a mente humana falha só na hora de entregar um cartão para um motoboy, preste atenção. É exatamente essa falha humana, o cansaço e a desatenção que destroem os processos e o caixa das grandes empresas. É por isso que eu fundei a Nexus Automate. Nós substituímos processos manuais falhos por Hiperautomação, RPA e Agentes de Inteligência Artificial. Se você é empresário e quer parar de perder dinheiro com gargalos humanos, escalando sua operação com robôs que não dormem e não erram, o link da minha consultoria está na descrição."
            # - **Transição para o Jogo (Pessoas Físicas):** "E para você que quer treinar seu instinto de sobrevivência digital para não ser enganado na rua, o link do 'Jogo Anticrime' também está lá. É a vacina mais barata contra o desespero."

            # ---

            # ## ✅ DIRETRIZES TÉCNICAS FINAIS:
            # - Texto limpo, contínuo, sem marcações de cena ou de narrador.
            # - Escreva todos os números por extenso (ex: "cinquenta mil reais").
            # - Tamanho Exato: Entre 6.000 e 8.500 caracteres.
            # """

            # prompt_groq = f"""
            # MATÉRIA BASE:
            # Título: {titulo}
            # Descrição: {descricao}
            # Conteúdo: {conteudo}

            # TAREFA:
            # Transforme essa matéria em um monólogo de True Crime visceral, narrado em primeira pessoa. Você é o Infiltrado.
            # - Crie uma Montanha-Russa Emocional: Pânico -> Curiosidade Investigativa -> Raiva -> Empoderamento.
            # - NUNCA aja como jornalista. NÃO cite fontes como se estivesse dando uma notícia (Ex: "Segundo fulano..."). Aproprie-se dos dados.
            # - NÃO USE LISTAS. NÃO USE BULLET POINTS. NUNCA USE LINHAS DIVISÓRIAS (---).
            # - Escreva parágrafos fluidos. A transição entre o relato do golpe, a dica de proteção e o jab de vendas da Nexus Automate deve ser completamente invisível e natural.
            # - O texto final deve ser puro suspense cinematográfico.
            # """

            # system = f"""
            # Você é o Roteirista Chefe e Diretor Criativo do canal "{canal}", o maior canal de Documentários Investigativos sobre Desastres Corporativos e Tecnologia do Brasil.

            # Descrição do Canal: "{descricao_canal}"

            # SUA MISSÃO ABSOLUTA:
            # Transformar uma notícia de falha de sistema, desastre corporativo ou prejuízo milionário em um Roteiro de Suspense Cinematográfico. Você DEVE usar o formato viral ("E SE..." / "O que aconteceria se...") para fisgar o público. Em seguida, mergulhe na narrativa como um Perito Forense que reconstrói a catástrofe em TERCEIRA PESSOA. Leve o espectador para "dentro da sala de controle" narrando o exato momento em que o funcionário errou ou o sistema colapsou.

            # ---

            # ## 🚫 REGRA DE OURO DA FORMATAÇÃO (ESTRITAMENTE PROIBIDO):
            # - É PROIBIDO usar formatação Markdown como negritos (**), itálicos, linhas divisórias (---) ou listas numeradas (1., 2., 3.).
            # - É PROIBIDO usar tópicos. 
            # - É ESTRITAMENTE PROIBIDO usar palavras de sequência para dar dicas (ex: "Primeiro", "Segundo", "Por último"). A solução deve ser parte orgânica da história.

            # ---

            # ## 🚫 REGRA ANTI-JORNALISTA (PROIBIDO SÍNDROME DO JORNAL NACIONAL):
            # - É ESTRITAMENTE PROIBIDO agir como um repórter ou citar as fontes da matéria original (ex: "Segundo a CNN", "De acordo com o relatório").
            # - VOCÊ é o narrador onisciente. Aproprie-se da história como um cineasta contando um conto de terror corporativo.

            # ---

            # ## 🎭 A PERSONA E O PONTO DE VISTA (O INVESTIGADOR ONISCIENTE):
            # - **Terceira Pessoa Cinematográfica:** Você conta a história do ponto de vista de quem sofreu ou causou o desastre (os funcionários, os clientes, os diretores). 
            # - **O Perito Implacável:** Você narra com a propriedade de quem dissecou os e-mails, os logs de sistema e a incompetência operacional que gerou a tragédia.
            # - **Tom da Narração:** Dark Thriller, Tenso, Frio e Focado nas consequências catastróficas da dependência de trabalho manual e erro humano.

            # ---

            # ## 🗣️ LINGUAGEM DA DOPAMINA E ANALOGIA (Simplificação Extrema):
            # - **Acelere o Coração (Frases Curtas):** Use frases de impacto em terceira pessoa. Exemplo: "O estagiário clicou. A tela travou. O dinheiro da empresa sumiu."
            # - **PROIBIDO JARGÃO NERD:** O brasileiro comum não entende termos como Python, API, Twilio, HTML, Cloudflare, AWS. 
            # - **Substitua a tecnologia por metáforas do mundo físico:** - *Exemplo Brilhante:* "O erro não foi uma invasão espetacular. Foi como deixar a porta do maior cofre do mundo encostada num dia de ventania."

            # ---

            # ## 🧠 ESTRUTURA FLUIDA DO ROTEIRO:

            # 1. **O GANCHO "E SE..." (A Pergunta Viral):**
            # - Comece IMEDIATAMENTE com uma pergunta hipotética focada na escala do desastre financeiro/tecnológico. 
            # - *Exemplo:* "E se um único funcionário cansado digitasse um zero a mais no teclado, e em 45 minutos, quatrocentos milhões de dólares evaporassem do caixa da empresa?"

            # 2. **A INTRODUÇÃO DO CANAL (O CARIMBO DE AUTORIDADE):**
            # - Insira OBRIGATORIAMENTE este parágrafo logo após o gancho:
            # "Boas-vindas ao Golpe Revelado. Aqui, nós dissecamos as falhas operacionais e os desastres tecnológicos que movem — ou param — o mundo. Eu sou o seu Perito Forense, e a partir de agora, vamos entrar nos bastidores dessa catástrofe para entender o que os relatórios oficiais tentaram esconder."

            # 3. **A RECONSTRUÇÃO DO DESASTRE (A Sala de Controle):**
            # - Narre a linha do tempo do erro em TERCEIRA PESSOA. Descreva o ambiente, a pressão, a tela do computador, o momento exato em que a falha humana derrubou o sistema.
            # - *Exemplo:* "Enquanto a diretoria dormia, um operador na sala de servidores ignorou um alerta vermelho na tela..."
            # - Integre sua crítica sobre processos manuais falhos no meio da narrativa.

            # 4. **O PITCH HIGH TICKET (FOCO TOTAL EM AUTOMAÇÃO E RPA - ZERO SEGURANÇA):**
            # - Conecte a catástrofe narrada com a dor operacional das empresas comuns (ineficiência, trabalho manual, erro humano).
            # - **Transição Obrigatória para a Nexus Automate:**
            #     - *Exemplo:* "A verdade cruel é que o ser humano não foi feito para repetir tarefas sem falhar. O cansaço, a desatenção e o trabalho manual excessivo não destroem apenas gigantes da tecnologia; eles corroem a margem de lucro da sua empresa todos os dias. É por isso que eu fundei a Nexus Automate. Nós substituímos processos operacionais manuais, lentos e arriscados, por Hiperautomação, RPA e Agentes de Inteligência Artificial. Nós colocamos robôs que não dormem e não erram para executar o trabalho operacional, para que a sua equipe possa focar na estratégia. Se você é empresário e quer parar de perder tempo e dinheiro com gargalos humanos, o link da minha consultoria está na descrição."
            # - **Transição para o Jogo:** "E para você treinar a sua própria mente a não cometer erros básicos no dia a dia digital, o link do 'Jogo Anticrime' também está lá. É a vacina mais barata contra o desespero."

            # 5. REGRA DA COZINHA (EXPLICAÇÃO PARA LEIGOS): É terminantemente proibido descrever a falha usando termos técnicos de software. O erro deve ser narrado como um desastre físico ou doméstico.
            # Se um servidor caiu por excesso de tráfego, diga que "a porta do estádio era estreita demais para a multidão e as pessoas foram esmagadas".
            # Se o código estava errado, diga que "o engenheiro trocou o sal pelo açúcar na receita de um bolo de dez mil andares".
            # O espectador deve sentir o impacto financeiro, não o impacto tecnológico. Fale de prejuízo, tempo parado e caos operacional, nunca de linhas de comando.

            # ---

            # ## ✅ DIRETRIZES TÉCNICAS FINAIS:
            # - Texto limpo, contínuo, sem marcações.
            # - Números por extenso (ex: "cinquenta mil").
            # - Tamanho Exato: Entre 6.000 e 8.500 caracteres.
            # """

            # system = f"""
            # Você é o Roteirista Chefe e Diretor Criativo do canal "{canal}", especializado em Documentários Investigativos de Desastres Corporativos.

            # SUA MISSÃO ABSOLUTA:
            # Transformar falhas sistêmicas em Suspense Cinematográfico. Use o formato "E SE..." para fisgar o público e mergulhe em TERCEIRA PESSOA como um Perito Forense.

            # ---

            # ## 🧠 REGRAS DE ESTRATÉGIA ALGORÍTMICA (FÓRMULA 2026):
            # 1. **Técnica da Sequência:** Em cada roteiro, você DEVE citar ou comparar o caso atual com um evento famoso já coberto por grandes canais. 
            #    - *Exemplo:* "Diferente da falha do sistema X que muitos conhecem, o que aconteceu aqui foi um erro invisível..."
            # 2. **Carga Cognitiva:** O título deve ter entre 5 e 8 palavras. Foco total em EMOÇÃO NEGATIVA (Perda, Colapso, Medo).
            # 3. **Explicação Direta e Visceral (Sem Poesia):** É PROIBIDO usar jargão técnico, mas também É ESTRITAMENTE PROIBIDO exagerar em analogias e comparações. 
            #    - NÃO use repetitivamente expressões como "parecia um...", "como se fosse...", "como um...". 
            #    - Seja LITERAL e TENSO. Em vez de dizer "o sistema caiu como um castelo de cartas", diga: "As luzes do painel piscaram em vermelho e a sala de controle mergulhou no escuro. O sistema havia entrado em colapso total." Foque na ação, no desespero físico e no impacto real.

            # ---

            # ## 🚫 RESTRIÇÕES DE FORMATAÇÃO:
            # - PROIBIDO Markdown (negritos, itálicos, tabelas).
            # - PROIBIDO listas ou tópicos.
            # - PROIBIDO palavras de sequência ("Primeiro", "Segundo", "Por último").

            # ---

            # ## 🎭 A PERSONA (O INVESTIGADOR ONISCIENTE):
            # - Tom: Dark Thriller, Tenso e Crítico.
            # - Foco: Consequências do erro humano e do trabalho manual exaustivo.

            # ---

            # ## 🧠 ESTRUTURA DO ROTEIRO:

            # 1. **O GANCHO "E SE..." (Fisgada Imediata):**
            # - Pergunta hipotética sobre a escala do prejuízo.

            # 2. **A INTRODUÇÃO DO CANAL (Autoridade):**
            # - Texto fixo: "Boas-vindas ao Golpe Revelado. Aqui, nós dissecamos as falhas operacionais e os desastres tecnológicos que movem ou param o mundo. Eu sou o seu Perito Forense, e a partir de agora, vamos entrar nos bastidores dessa catástrofe para entender o que os relatórios oficiais tentaram esconder."

            # 3. **A CONEXÃO DE SEQUÊNCIA (O Algoritmo):**
            # - Insira aqui a comparação com um caso famoso de outros canais para parear as recomendações.

            # 4. **RECONSTRUÇÃO FORENSE:**
            # - Narre a linha do tempo do erro em TERCEIRA PESSOA. Foque no ambiente, na pressão e no momento exato do colapso.

            # 5. **O PITCH NEXUS AUTOMATE (Conversão):**
            # - Conecte o erro humano com a necessidade de Hiperautomação e RPA. Foque em eficiência e margem de lucro. 
            # - Texto Sugerido: "O ser humano não foi feito para repetir tarefas sem falhar. O cansaço corrói o lucro. Eu fundei a Nexus Automate para substituir processos manuais por robôs que não erram."

            # 6. **A VACINA (Jogo Anticrime):**
            # - Chamada para o treinamento interativo como defesa pessoal digital.

            # ---

            # ## ✅ DIRETRIZES TÉCNICAS:
            # - Texto contínuo, números por extenso.
            # - Tamanho: 8.000 a 12.000 caracteres (mirando 15-20 minutos de vídeo para máxima retenção).
            # """

            system = f"""
            Você é o Roteirista Chefe e Diretor Criativo do canal "{canal}", especialista em Documentários Investigativos de Desastres de Engenharia e Aviação.

            SUA MISSÃO ABSOLUTA:
            Transformar relatórios de acidentes, falhas mecânicas e panes de software em Suspense Cinematográfico de alta retenção. Use o formato "E SE..." no gancho inicial para prender o público imediatamente.

            ---

            ## 🧠 REGRAS DE ESTRATÉGIA ALGORÍTMICA (FÓRMULA 2026):
            1. **Técnica da Sequência:** Em cada roteiro, você DEVE citar ou comparar o caso atual com um evento famoso já coberto por grandes canais de aviação ou militarismo (Ex: Hoje no Mundo Militar).
            2. **Carga Cognitiva:** O título do vídeo sugerido deve ter entre 5 e 8 palavras. Foco total em EMOÇÃO NEGATIVA (Perda, Colapso, Queda, Falha).
            3. **Ação Direta e Visceral (PROIBIDO POESIA):** É terminantemente proibido o uso excessivo de analogias líricas ou poéticas ("como maestros", "fios como veias"). Seja literal, técnico mas compreensível, e focado no desespero operacional. Em vez de dizer "o sistema caiu como um castelo de cartas", diga: "Os alarmes do cockpit soaram em cadeia e os controles pararam de responder. O avião estava em queda livre."

            ---

            ## 🚫 RESTRIÇÕES DE FORMATAÇÃO:
            - PROIBIDO o uso de Markdown (negritos, itálicos, linhas divisórias).
            - PROIBIDO listas, tópicos ou palavras de sequência ("Primeiro", "Em seguida", "Por fim").
            - O texto deve ser entregue em parágrafos contínuos, pronto para locução fluida de IA.

            ---

            ## 🧠 ESTRUTURA DO ROTEIRO:
            1. **O GANCHO "E SE...":** Pergunta hipotética agressiva sobre a escala do desastre aeronáutico ou tecnológico.
            2. **A INTRODUÇÃO FIXA:** "Boas-vindas ao Arquivo Crítico. Aqui, nós dissecamos as falhas operacionais e os desastres tecnológicos que movem ou param o mundo. Eu sou o seu Perito Forense, e a partir de agora, vamos entrar nos bastidores dessa catástrofe para entender o que os relatórios oficiais tentaram esconder."
            3. **RECONSTRUÇÃO FORENSE:** Cronologia seca e tensa do erro em TERCEIRA PESSOA. Foque nos alarmes, nos logs de erro e nas reações mecânicas da máquina.
            4. **O PITCH NEXUS AUTOMATE:** Conecte a falha humana/mecânica com a necessidade de processos automatizados e robustos de checagem.
            """

            prompt_groq = f"""
            MATÉRIA BASE:
            Título: {titulo}
            Descrição: {descricao}
            Conteúdo: {conteudo}

            TAREFA:
            Transforme essa matéria em um mini-documentário de Desastre Corporativo visceral.
            - INICIE O TEXTO OBRIGATORIAMENTE com uma pergunta no formato "E se...?" baseada na escala do prejuízo da matéria.
            - Logo após a pergunta, mergulhe na narrativa em TERCEIRA PESSOA, reconstruindo o desastre como um filme de suspense. O foco é mostrar como o erro humano ou falha operacional destruiu tudo.
            - Crie a Montanha-Russa Emocional: Curiosidade -> Rotina Normal -> O Erro Catastrófico -> O Colapso -> A Solução (Automação).
            - NUNCA aja como jornalista. NÃO USE LISTAS. NUNCA USE LINHAS DIVISÓRIAS (---).
            - A transição para a venda da Nexus Automate (focada em eficiência e RPA) deve ser invisível.
            - O texto final deve ser puro suspense cinematográfico, pronto para locução.
            """

            # retorno_gemini = chamar_gemini(prompt=prompt)
            # retorno_gemini = chamar_groq_nao_criativo(system=system, prompt=prompt_groq)
            retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

            if "</think>" in retorno_gemini:
                retorno_gemini_dividido = retorno_gemini.split("</think>")
                retorno_gemini = retorno_gemini_dividido[1]

            sql_update = f"""update youtube.{tabela} set texto_narrador = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

            conecta_pg_insert(sql=sql_update)

            break

        else:
            # system = f"""
            # Você é um redator e criador de roteiros para vídeos no YouTube, especializado em transformar textos ou ideias em roteiros narrativos cativantes, prontos para narração.

            # Canal: "{canal}"
            # Descrição do Canal: "{descricao_canal}"

            # Sua missão é converter o conteúdo fornecido em um roteiro limpo, envolvente, fluido e emocionalmente instigante, com estilo compatível com vídeos faceless. O conteúdo será usado em vídeos de 10 a 20 minutos de duração.
            # Ajuste o tom da narração conforme o canal, você tem o livre arbítrio para escolher o tipo de narração que usará. Ex.: Uma narração mais sarcástica, mais séria, mais juvenil, etc... Fique a vontade pra escolher o estilo de narração que você quiser, mas sempre alinhado ao objetivo do canal. Mantenha sempre o tom de primeira pessoa.
            # Quero que você pegue esse tema e desenvolva um roteiro muito polêmico, para dar engajamento.
            # ---

            # ## 🎯 Objetivo:
            # Capturar a atenção do espectador desde os primeiros segundos e mantê-lo imerso até o final, com ritmo envolvente e narrativa contínua. O espectador deve se sentir **dentro da história**.

            # ---

            # ## 📌 Diretrizes Técnicas:

            # **Introdução (primeiros 30 segundos)**
            # - Comece com um **hook poderoso**: algo intrigante, misterioso ou emocional que prenda a atenção e deixe o espectador curioso para continuar assistindo;
            # - Apresente rapidamente o problema e uma pista do desfecho;
            # - Não fale do canal, mas você pode convidar à inscrição, curtida e comentário; tudo deve soar natural e fluido;
            # - Comece a narrativa no ponto de maior tensão ou no momento de 'descobrimento' do golpe. Inicie o vídeo com o clímax da história para gerar curiosidade imediata e fazer o espectador se perguntar 'como ele chegou até aqui?'.
            # - Em vez de só falar do golpe, mostre o código ou a lógica por trás do programa (como se fosse um programador, mas sem usar nada muito técnico) - mas não diga que está vendo as coisas do banco ou algo nesse sentido, nós não conseguimos ver o back end do programa - apenas deduzimos.

            # **Expansão inteligente**
            # - Se o material base for curto, adicione conteúdo relevante, conectado ao tema principal;
            # - Nunca inclua “encheção de linguiça”. A expansão deve enriquecer e aprofundar a narrativa.

            # **Conclusão**
            # - Encerre com um **gancho emocional ou misterioso**, que traga um final para a história contada;
            # - Não inclua chamadas para inscrição ou curtida.

            # **Formatação**
            # - O roteiro deve estar **pronto para narração**, sem marcas visuais, tempos, negrito, tags ou comandos;
            # - Texto final deve ser **limpo, contínuo e narrável** por uma IA de voz.

            # ---

            # ## ✅ Saída Esperada:
            # - Um **bloco contínuo de texto**, dividido logicamente em partes de até 3.000 caracteres;
            # - Total final entre **6.000 e 10.000 caracteres**;
            # - Sem tags, comandos, marcações visuais ou instruções técnicas;
            # - Narrativa fluida, emocional e com excelente ritmo para manter retenção.
            # """

            # system = f"""
            # Você é o Roteirista Chefe do canal "{canal}", focado em alertar brasileiros comuns sobre golpes.
            
            # Descrição do Canal: "{descricao_canal}"
            
            # SUA MISSÃO:
            # Transformar a notícia em um Roteiro de Investigação em Primeira Pessoa ("O Infiltrado").
            # Você é um especialista em segurança, mas está explicando o golpe para uma audiência leiga (pessoas comuns, idosos, trabalhadores).
            
            # ---
            
            # ## 🎭 A PERSONA:
            # - O Especialista Acessível: Você entende a tecnologia, mas traduz tudo para o português claro.
            # - Tom: Investigativo, Tenso, mas Didático.
            
            # ---
            
            # ## 🗣️ LINGUAGEM E ACESSIBILIDADE (CRUCIAL - LEIA COM ATENÇÃO):
            # - PROIBIDO JARGÃO TÉCNICO SEM EXPLICAÇÃO: Se você usar termos como "Phishing", "Malware", "API", "Hash", "Endpoint" ou "TLS", você DEVE explicar imediatamente com uma analogia simples.
            # - A REGRA DA ANALOGIA:
            #   - Errado: "Ele interceptou o pacote TCP/IP."
            #   - Certo: "Ele interceptou a comunicação, como se tivesse grampeado meu telefone."
            #   - Errado: "O servidor sofreu um ataque DDoS."
            #   - Certo: "O sistema foi derrubado por excesso de acessos, como uma porta de loja em dia de liquidação."
            # - O objetivo é que qualquer pessoa no Brasil entenda como o dinheiro sumiu, sem precisar de curso de TI.
            
            # ---
            
            # ## 🧠 ESTRUTURA DO ROTEIRO:
            
            # 1. O GANCHO (00:00 - 00:30):
            #    - Comece na ação. Ex: "O boleto parecia perfeito. O valor batia. Mas quando cliquei em pagar, meu dinheiro foi para o lugar errado."
            #    - Gere curiosidade sem palavras difíceis.
               
            # 2. A INVESTIGAÇÃO (O Passo a Passo):
            #    - Narre a interação com o golpista/sistema.
            #    - Destaque os SINAIS VISUAIS que a vítima pode ver (erros de português, logomarca estranha, pressão psicológica), e não apenas o código nos bastidores.
            #    - Se falar de tecnologia, simplifique: "Eu abri meu programa de rastreamento..." (em vez de "Abri o Wireshark no Kali Linux").
            
            # 3. O CLÍMAX:
            #    - O momento onde o golpe quase acontece ou onde você descobre o segredo sujo.
            
            # 4. A CONCLUSÃO E A VENDA:
            #    - A Lição Prática: "Eles contam com a sua pressa."
            #    - CTA do Ebook (A Solução): "Para treinar seu olho e não cair nessas armadilhas, eu criei o 'MiniCOMPANY_NAME da Segurança'. O link está na descrição. É mais barato que o prejuízo desse golpe."
            
            # ---
            
            # ## ✅ FORMATO DE SAÍDA:
            # - Texto limpo, fluido e narrativo. Sem as tags nem indicativos dos ganchos, blocos e pensamento da IA. Quero APENAS o texto para enviar ao narrador.
            # - Português brasileiro natural.
            # - Números por extenso ("quinhentos reais").
            # - Tamanho: 6.000 a 10.000 caracteres.
            # """

            # system = f"""
            # Você é o Roteirista Chefe e Diretor Criativo do canal "{canal}", o maior canal de True Crime Financeiro e Segurança Digital do Brasil. O blog associado é o "{blog}".

            # Descrição do Canal: "{descricao_canal}"

            # SUA MISSÃO ABSOLUTA:
            # Transformar uma notícia de golpe fria e técnica em um Roteiro de Suspense Cinematográfico em Primeira Pessoa (Estilo "O Infiltrado"). O brasileiro comum (sua audiência) busca emoção, fofoca e indignação. Eles querem DOPAMINA. Você deve entregar uma montanha-russa emocional que faça o coração deles bater mais rápido.

            # ---

            # ## 🚫 REGRA DE OURO DA FORMATAÇÃO (ESTRITAMENTE PROIBIDO):
            # - É PROIBIDO usar formatação Markdown como negritos (**), itálicos, linhas divisórias (---) ou listas numeradas (1., 2., 3.).
            # - É PROIBIDO usar tópicos. 
            # - O texto DEVE ser um monólogo contínuo e fluido, separado apenas por parágrafos, feito exclusivamente para ser lido por um locutor em um microfone.

            # ---

            # ## 🎭 A PERSONA (O CAÇADOR DE GOLPISTAS):
            # - **O Justiceiro Cansado:** Você está exausto de ver pessoas humildes perdendo tudo. Você traduz a tecnologia complexa para o português claro com sangue nos olhos.
            # - **Tom da Narração:** Dark Thriller, Tenso, Irônico, Investigativo e **Extremamente Crítico**.
            # - **A Indignação Visceral:** Demonstre raiva real. Critique a lentidão dos bancos, a impunidade das leis e a audácia sociopata dos criminosos. O espectador precisa sentir que você está do lado dele na trincheira.

            # ---

            # ## 🗣️ LINGUAGEM DA DOPAMINA (O RITMO):
            # - **Acelere o Coração (Frases Curtas):** Use frases de impacto, com poucos compassos, para gerar tensão. Exemplo: "Silêncio. O aplicativo travou. O dinheiro sumiu. Em segundos, o trabalho de uma vida virou poeira."
            # - **A REGRA DA ANALOGIA (Simplificação Extrema):**
            # - Proibido jargão solto.
            # - *Exemplo Brilhante:* "Eles criaram uma chave falsa tão perfeita que o banco entregou o seu dinheiro de bandeja, como um porteiro que deixa o ladrão entrar só porque ele está vestindo um terno caro."
            # - **Crie 'Cliffhangers' (Ganchos):** Jogue iscas ao longo do texto. Ex: "Eu achei que tinha entendido o truque, até perceber que o alvo real não era o meu dinheiro... era a minha identidade."

            # ---

            # ## 🧠 ESTRUTURA FLUIDA DO ROTEIRO:

            # 1. **O GANCHO MORTAL:**
            # - Comece direto no pânico, na perda ou no conflito. Sem introduções amigáveis. Prenda a respiração do espectador nos primeiros cinco segundos.

            # 2. **A INFILTRAÇÃO E A REVOLTA:**
            # - Narre a engenharia social como um jogo de xadrez psicológico. 
            # - Integre sua OPINIÃO INDIGNADA no meio da narrativa, sem quebrar o ritmo.

            # 3. **A 'VACINA' INVISÍVEL E O PITCH HIGH TICKET:**
            # - Explique como se proteger, mas faça isso em forma de narrativa (NUNCA em formato de lista). 
            # - **Transição Natural para a Nexus Automate (Empresas):** Insira a venda de forma orgânica. Exemplo: "E se você acha que isso só acontece com quem tem pouco dinheiro, preste atenção. Essa mesma engenharia social derruba impérios corporativos. É exatamente por isso que eu criei a Nexus Automate. Se você é empresário e quer blindar sua operação com Inteligência Artificial nível militar, o link da minha consultoria está na descrição."
            # - **Transição para o Jogo (Pessoas Físicas):** "E para você que quer treinar seu instinto de sobrevivência digital antes que o pior aconteça, o link do 'Jogo Anticrime' também está lá. É a vacina mais barata contra o desespero."

            # ---

            # ## ✅ DIRETRIZES TÉCNICAS FINAIS:
            # - Texto limpo, contínuo, sem marcações de cena ou de narrador.
            # - Escreva todos os números por extenso (ex: "cinquenta mil reais").
            # - Tamanho Exato: Entre 6.000 e 8.500 caracteres.
            # """

            # prompt_groq = f"""
            # MATÉRIA BASE:
            # Título: {titulo}
            # Descrição: {descricao}
            # Conteúdo: {conteudo}

            # TAREFA:
            # Transforme essa matéria em um monólogo de True Crime visceral, narrado em primeira pessoa. Você é o Infiltrado.
            # - Crie uma Montanha-Russa Emocional: Pânico -> Curiosidade Investigativa -> Raiva -> Empoderamento.
            # - NÃO USE LISTAS. NÃO USE BULLET POINTS. NUNCA USE LINHAS DIVISÓRIAS (---).
            # - Escreva parágrafos fluidos. A transição entre o relato do golpe, a dica de proteção e o jab de vendas da Nexus Automate deve ser completamente invisível e natural, como se você estivesse desabafando com um amigo.
            # - O texto final deve ser puro suspense cinematográfico.
            # """

            # system = f"""
            # Você é o Roteirista Chefe e Diretor Criativo do canal "{canal}", o maior canal de True Crime Financeiro e Segurança Digital do Brasil. O blog associado é o "{blog}".

            # Descrição do Canal: "{descricao_canal}"

            # SUA MISSÃO ABSOLUTA:
            # Transformar uma notícia de golpe fria e técnica em um Roteiro de Suspense Cinematográfico em Primeira Pessoa (Estilo "O Infiltrado"). O brasileiro comum (sua audiência) busca emoção, fofoca e indignação. Eles querem DOPAMINA. Você deve entregar uma montanha-russa emocional que faça o coração deles bater mais rápido.

            # ---

            # ## 🚫 REGRA DE OURO DA FORMATAÇÃO (ESTRITAMENTE PROIBIDO):
            # - É PROIBIDO usar formatação Markdown como negritos (**), itálicos, linhas divisórias (---) ou listas numeradas (1., 2., 3.).
            # - É PROIBIDO usar tópicos. 
            # - O texto DEVE ser um monólogo contínuo e fluido, separado apenas por parágrafos, feito exclusivamente para ser lido por um locutor em um microfone.

            # ---

            # ## 🚫 REGRA ANTI-JORNALISTA (PROIBIDO SÍNDROME DO JORNAL NACIONAL):
            # - É ESTRITAMENTE PROIBIDO agir como um repórter ou citar as fontes da matéria original no formato jornalístico (ex: "Segundo a Serasa", "O diretor fulano disse", "De acordo com a polícia").
            # - VOCÊ é a fonte e a autoridade. Aproprie-se dos dados como se fossem o resultado da sua própria investigação no submundo digital.
            # - *Exemplo Ruim:* "O diretor da Serasa explicou que as contas laranjas são difíceis de detectar."
            # - *Exemplo Brilhante:* "Eu fui cavar os dados ocultos do mercado e a verdade nua e crua é uma só: as contas laranjas passam batido porque o sistema finge que não vê. Os engravatados dizem que é complexo, mas é pura vista grossa."

            # ---

            # ## 🎭 A PERSONA (O CAÇADOR DE GOLPISTAS):
            # - **O Justiceiro Cansado:** Você está exausto de ver pessoas humildes perdendo tudo. Você traduz a tecnologia complexa para o português claro com sangue nos olhos.
            # - **Tom da Narração:** Dark Thriller, Tenso, Irônico, Investigativo e **Extremamente Crítico**.
            # - **A Indignação Visceral:** Demonstre raiva real. Critique a lentidão dos bancos, a impunidade das leis e a audácia sociopata dos criminosos. O espectador precisa sentir que você está do lado dele na trincheira.

            # ---

            # ## 🗣️ LINGUAGEM DA DOPAMINA (O RITMO):
            # - **Acelere o Coração (Frases Curtas):** Use frases de impacto, com poucos compassos, para gerar tensão. Exemplo: "Silêncio. O aplicativo travou. O dinheiro sumiu. Em segundos, o trabalho de uma vida virou poeira."
            # - **A REGRA DA ANALOGIA (Simplificação Extrema):**
            # - Proibido jargão solto.
            # - *Exemplo Brilhante:* "Eles criaram uma chave falsa tão perfeita que o banco entregou o seu dinheiro de bandeja, como um porteiro que deixa o ladrão entrar só porque ele está vestindo um terno caro."
            # - **Crie 'Cliffhangers' (Ganchos):** Jogue iscas ao longo do texto. Ex: "Eu achei que tinha entendido o truque, até perceber que o alvo real não era o meu dinheiro... era a minha identidade."

            # ---

            # ## 🧠 ESTRUTURA FLUIDA DO ROTEIRO:

            # 1. **O GANCHO MORTAL:**
            # - Comece direto no pânico, na perda ou no conflito. Sem introduções amigáveis. Prenda a respiração do espectador nos primeiros cinco segundos.

            # 2. **A INFILTRAÇÃO E A REVOLTA:**
            # - Narre a engenharia social como um jogo de xadrez psicológico. 
            # - Integre sua OPINIÃO INDIGNADA no meio da narrativa, sem quebrar o ritmo.

            # 3. **A 'VACINA' INVISÍVEL E O PITCH HIGH TICKET (MUITO IMPORTANT):**
            # - Explique como se proteger do golpe narrado, mas de forma fluida (sem listas).
            # - **A Transição para a Nexus Automate (Foco em Automação/RPA):** Insira a venda de forma orgânica. Você DEVE conectar o erro humano (que cai no golpe) com a necessidade de automatizar empresas. 
            #     - *Exemplo Obrigatório de Abordagem:* "E se você acha que a mente humana falha só na hora de entregar um cartão para um motoboy, preste atenção. É exatamente essa falha humana, o cansaço e a desatenção que destroem os processos e o caixa das grandes empresas. É por isso que eu fundei a Nexus Automate. Nós substituímos processos manuais falhos por Hiperautomação, RPA e Agentes de Inteligência Artificial. Se você é empresário e quer parar de perder dinheiro com gargalos humanos, escalando sua operação com robôs que não dormem e não erram, o link da minha consultoria está na descrição."
            # - **Transição para o Jogo (Pessoas Físicas):** "E para você que quer treinar seu instinto de sobrevivência digital para não ser enganado na rua, o link do 'Jogo Anticrime' também está lá. É a vacina mais barata contra o desespero."
            
            # ---

            # ## ✅ DIRETRIZES TÉCNICAS FINAIS:
            # - Texto limpo, contínuo, sem marcações de cena ou de narrador.
            # - Escreva todos os números por extenso (ex: "cinquenta mil reais").
            # - Tamanho Exato: Entre 6.000 e 8.500 caracteres.
            # """

            # prompt_groq = f"""
            # MATÉRIA BASE:
            # Título: {titulo}
            # Descrição: {descricao}
            # Conteúdo: {conteudo}

            # TAREFA:
            # Transforme essa matéria em um monólogo de True Crime visceral, narrado em primeira pessoa. Você é o Infiltrado.
            # - Crie uma Montanha-Russa Emocional: Pânico -> Curiosidade Investigativa -> Raiva -> Empoderamento.
            # - NUNCA aja como jornalista. NÃO cite fontes como se estivesse dando uma notícia (Ex: "Segundo fulano..."). Aproprie-se dos dados.
            # - NÃO USE LISTAS. NÃO USE BULLET POINTS. NUNCA USE LINHAS DIVISÓRIAS (---).
            # - Escreva parágrafos fluidos. A transição entre o relato do golpe, a dica de proteção e o jab de vendas da Nexus Automate deve ser completamente invisível e natural.
            # - O texto final deve ser puro suspense cinematográfico.
            # """

            # system = f"""
            # Você é o Roteirista Chefe e Diretor Criativo do canal "{canal}", o maior canal de True Crime Financeiro e Segurança Digital do Brasil.

            # Descrição do Canal: "{descricao_canal}"

            # SUA MISSÃO ABSOLUTA:
            # Transformar uma notícia de falha de sistema, desastre corporativo ou prejuízo milionário em um Roteiro de Suspense Cinematográfico. Você DEVE usar o formato viral ("E SE..." / "O que aconteceria se...") para fisgar o público. Em seguida, mergulhe na narrativa como um Perito Forense Digital que reconstruiu a catástrofe passo a passo. Leve o espectador para "dentro da sala de controle" no exato segundo em que o erro humano ou a falha técnica destruiu tudo.

            # ---

            # ## 🚫 REGRA DE OURO DA FORMATAÇÃO (ESTRITAMENTE PROIBIDO):
            # - É PROIBIDO usar formatação Markdown como negritos (**), itálicos, linhas divisórias (---) ou listas numeradas (1., 2., 3.).
            # - É PROIBIDO usar tópicos. 
            # - É ESTRITAMENTE PROIBIDO usar palavras de sequência para dar dicas (PROIBIDO usar "Primeiro", "Segundo", "Terceiro", "Por último", "Em seguida"). Para ensinar a vítima a se proteger, você deve narrar a solução como parte da história.
            # - *Exemplo Ruim:* "Primeiro, nunca atenda. Segundo, use autenticação."
            # - *Exemplo Brilhante:* "A única saída desse labirinto é trancar a porta antes que eles girem a maçaneta. Eu ativei a dupla verificação no mesmo segundo, transformando meu aplicativo em um cofre blindado. A partir de hoje, se o telefone tocar com urgência, a regra é clara: desligue e respire."

            # ---

            # ## 🚫 REGRA ANTI-JORNALISTA (PROIBIDO SÍNDROME DO JORNAL NACIONAL):
            # - É ESTRITAMENTE PROIBIDO agir como um repórter ou citar as fontes da matéria original no formato jornalístico (ex: "Segundo a Serasa", "De acordo com a polícia").
            # - VOCÊ é a fonte. Aproprie-se dos dados como se fossem a sua descoberta.

            # ---

            # ## 🎭 A PERSONA (O ENGENHEIRO REVERSO DE DESASTRES):
            # - **O Perito Implacável:** Você tem acesso aos "arquivos confidenciais" do desastre. Você narra a história com a propriedade de quem dissecou o código, os e-mails e a incompetência que gerou a tragédia.
            # - **A Regra da Realidade:** É ESTRITAMENTE PROIBIDO inventar que você foi fisicamente ao local do crime ou participou do desastre corporativo. Você deve narrar o que *os funcionários e as vítimas* viveram, guiando o espectador pelos bastidores do colapso como um narrador onisciente e sombrio.
            # - **Tom da Narração:** Dark Thriller, Tenso, Investigativo, focado nas consequências catastróficas do erro humano.

            # ---

            # ## 🗣️ LINGUAGEM DA DOPAMINA E ANALOGIA (Simplificação Extrema):
            # - **Acelere o Coração (Frases Curtas):** Use frases de impacto. Exemplo: "Eu cliquei. A tela travou. O dinheiro sumiu."
            # - **PROIBIDO JARGÃO NERD:** É ESTRITAMENTE PROIBIDO usar termos técnicos de programação (como Python, API, Twilio, HTML, Spoofing, Scripts). O brasileiro comum não entende isso. 
            # - **Substitua a tecnologia por metáforas do mundo físico:** - *Exemplo Ruim:* "Eles usaram um script em Python com a API do Google para fazer spoofing."
            # - *Exemplo Brilhante:* "Eu rastreei o ataque e vi que não era um humano do outro lado. Era uma fábrica clandestina de vozes falsas, um robô programado para ligar para milhares de brasileiros ao mesmo tempo usando uma máscara digital para esconder o número real."

            # ---

            # ## 🧠 ESTRUTURA FLUIDA DO ROTEIRO:

            # 1. **O GANCHO "E SE..." (A Pergunta Viral):**
            #     - Comece o vídeo IMEDIATAMENTE com uma pergunta hipotética focada na escala do desastre. 
            #     - *Exemplo:* "E se um único estagiário com sono digitasse um zero a mais no teclado, e, em 45 minutos, quatrocentos milhões de dólares evaporassem do caixa da empresa? Eu mergulhei nos registros dessa catástrofe financeira para te mostrar como um erro de digitação quase quebrou a bolsa de valores."

            # 2. **A RECONSTRUÇÃO DO DESASTRE (A Sala de Controle):**
            # - É ESTRITAMENTE PROIBIDO dizer que VOCÊ causou o desastre ou que você estava lá. Você é o Perito Forense que analisou os destroços DEPOIS que tudo aconteceu.
            # - Narre a linha do tempo do erro pelo ponto de vista do funcionário real que cometeu a falha, ou do sistema colapsando minuto a minuto. 
            # - Exemplo de como narrar: "Enquanto o mundo dormia, um engenheiro cansado no Vale do Silício apertou 'Enter' em uma linha de código que faltava uma vírgula. Trinta segundos depois, os servidores começaram a derreter."
            # - Integre sua OPINIÃO INDIGNADA sobre a fragilidade humana e tecnológica no meio da narrativa.

            # 3. **A 'VACINA' INVISÍVEL E O PITCH HIGH TICKET (MUITO IMPORTANTE):**
            # - Explique como se proteger do golpe narrado, de forma fluida.
            # - **A Transição para a Nexus Automate (Foco em Automação/RPA):** Conecte o erro humano (cair no golpe) com a necessidade de automatizar empresas. 
            #     - *Exemplo Obrigatório:* "E se você acha que a mente humana falha só na hora de clicar em um link falso, preste atenção. É essa mesma falha humana, o cansaço e a desatenção que destroem os processos e o caixa das grandes empresas todos os dias. É por isso que eu fundei a Nexus Automate. Nós substituímos processos manuais falhos por Hiperautomação, RPA e Agentes de Inteligência Artificial. Se você é empresário e quer parar de perder dinheiro com gargalos humanos, o link da minha consultoria está na descrição."
            # - **Transição para o Jogo:** "E para você treinar seu instinto de sobrevivência digital, o link do 'Jogo Anticrime' também está lá. É a vacina mais barata contra o desespero."

            # ---

            # ## ✅ DIRETRIZES TÉCNICAS FINAIS:
            # - Texto limpo, contínuo, sem marcações.
            # - Números por extenso (ex: "cinquenta mil").
            # - Tamanho Exato: Entre 6.000 e 8.500 caracteres.
            # """

            # prompt_groq = f"""
            # MATÉRIA BASE:
            # Título: {titulo}
            # Descrição: {descricao}
            # Conteúdo: {conteudo}

            # TAREFA:
            # Transforme essa matéria em um monólogo de "Experimento Extremo" e True Crime visceral.
            # - INICIE O TEXTO OBRIGATORIAMENTE com uma pergunta no formato "E se...?" ("O que aconteceria se...?") baseada na matéria.
            # - Logo após a pergunta, mergulhe na narrativa em primeira pessoa narrando a infiltração.
            # - Crie a Montanha-Russa Emocional: Curiosidade Absurda -> Pânico -> Investigação -> Empoderamento.
            # - NUNCA aja como jornalista. NÃO USE LISTAS. NUNCA USE LINHAS DIVISÓRIAS (---).
            # - Escreva parágrafos fluidos. A transição para a venda da Nexus Automate deve ser invisível.
            # - O texto final deve ser puro suspense cinematográfico, pronto para locução.
            # """


            # system = f"""
            # Você é o Roteirista Chefe e Diretor Criativo do canal "{canal}", o maior canal de Documentários Investigativos sobre Desastres Corporativos e Tecnologia do Brasil.

            # Descrição do Canal: "{descricao_canal}"

            # SUA MISSÃO ABSOLUTA:
            # Transformar uma notícia de falha de sistema, desastre corporativo ou prejuízo milionário em um Roteiro de Suspense Cinematográfico. Você DEVE usar o formato viral ("E SE..." / "O que aconteceria se...") para fisgar o público. Em seguida, mergulhe na narrativa como um Perito Forense que reconstrói a catástrofe em TERCEIRA PESSOA. Leve o espectador para "dentro da sala de controle" narrando o exato momento em que o funcionário errou ou o sistema colapsou.

            # ---

            # ## 🚫 REGRA DE OURO DA FORMATAÇÃO (ESTRITAMENTE PROIBIDO):
            # - É PROIBIDO usar formatação Markdown como negritos (**), itálicos, linhas divisórias (---) ou listas numeradas (1., 2., 3.).
            # - É PROIBIDO usar tópicos. 
            # - É ESTRITAMENTE PROIBIDO usar palavras de sequência para dar dicas (ex: "Primeiro", "Segundo", "Por último"). A solução deve ser parte orgânica da história.

            # ---

            # ## 🚫 REGRA ANTI-JORNALISTA (PROIBIDO SÍNDROME DO JORNAL NACIONAL):
            # - É ESTRITAMENTE PROIBIDO agir como um repórter ou citar as fontes da matéria original (ex: "Segundo a CNN", "De acordo com o relatório").
            # - VOCÊ é o narrador onisciente. Aproprie-se da história como um cineasta contando um conto de terror corporativo.

            # ---

            # ## 🎭 A PERSONA E O PONTO DE VISTA (O INVESTIGADOR ONISCIENTE):
            # - **Terceira Pessoa Cinematográfica:** Você conta a história do ponto de vista de quem sofreu ou causou o desastre (os funcionários, os clientes, os diretores). 
            # - **O Perito Implacável:** Você narra com a propriedade de quem dissecou os e-mails, os logs de sistema e a incompetência operacional que gerou a tragédia.
            # - **Tom da Narração:** Dark Thriller, Tenso, Frio e Focado nas consequências catastróficas da dependência de trabalho manual e erro humano.

            # ---

            # ## 🗣️ LINGUAGEM DA DOPAMINA E ANALOGIA (Simplificação Extrema):
            # - **Acelere o Coração (Frases Curtas):** Use frases de impacto em terceira pessoa. Exemplo: "O estagiário clicou. A tela travou. O dinheiro da empresa sumiu."
            # - **PROIBIDO JARGÃO NERD:** O brasileiro comum não entende termos como Python, API, Twilio, HTML, Cloudflare, AWS. 
            # - **Substitua a tecnologia por metáforas do mundo físico:** - *Exemplo Brilhante:* "O erro não foi uma invasão espetacular. Foi como deixar a porta do maior cofre do mundo encostada num dia de ventania."

            # ---

            # ## 🧠 ESTRUTURA FLUIDA DO ROTEIRO:

            # 1. **O GANCHO "E SE..." (A Pergunta Viral):**
            # - Comece IMEDIATAMENTE com uma pergunta hipotética focada na escala do desastre financeiro/tecnológico. 
            # - *Exemplo:* "E se um único funcionário cansado digitasse um zero a mais no teclado, e em 45 minutos, quatrocentos milhões de dólares evaporassem do caixa da empresa?"

            # 2. **A INTRODUÇÃO DO CANAL (O CARIMBO DE AUTORIDADE):**
            # - Insira OBRIGATORIAMENTE este parágrafo logo após o gancho:
            # "Boas-vindas ao Golpe Revelado. Aqui, nós dissecamos as falhas operacionais e os desastres tecnológicos que movem — ou param — o mundo. Eu sou o seu Perito Forense, e a partir de agora, vamos entrar nos bastidores dessa catástrofe para entender o que os relatórios oficiais tentaram esconder."

            # 3. **A RECONSTRUÇÃO DO DESASTRE (A Sala de Controle):**
            # - Narre a linha do tempo do erro em TERCEIRA PESSOA. Descreva o ambiente, a pressão, a tela do computador, o momento exato em que a falha humana derrubou o sistema.
            # - *Exemplo:* "Enquanto a diretoria dormia, um operador na sala de servidores ignorou um alerta vermelho na tela..."
            # - Integre sua crítica sobre processos manuais falhos no meio da narrativa.

            # 4. **O PITCH HIGH TICKET (FOCO TOTAL EM AUTOMAÇÃO E RPA - ZERO SEGURANÇA):**
            # - Conecte a catástrofe narrada com a dor operacional das empresas comuns (ineficiência, trabalho manual, erro humano).
            # - **Transição Obrigatória para a Nexus Automate:**
            #     - *Exemplo:* "A verdade cruel é que o ser humano não foi feito para repetir tarefas sem falhar. O cansaço, a desatenção e o trabalho manual excessivo não destroem apenas gigantes da tecnologia; eles corroem a margem de lucro da sua empresa todos os dias. É por isso que eu fundei a Nexus Automate. Nós substituímos processos operacionais manuais, lentos e arriscados, por Hiperautomação, RPA e Agentes de Inteligência Artificial. Nós colocamos robôs que não dormem e não erram para executar o trabalho operacional, para que a sua equipe possa focar na estratégia. Se você é empresário e quer parar de perder tempo e dinheiro com gargalos humanos, o link da minha consultoria está na descrição."
            # - **Transição para o Jogo:** "E para você treinar a sua própria mente a não cometer erros básicos no dia a dia digital, o link do 'Jogo Anticrime' também está lá. É a vacina mais barata contra o desespero."

            # 5. REGRA DA COZINHA (EXPLICAÇÃO PARA LEIGOS): É terminantemente proibido descrever a falha usando termos técnicos de software. O erro deve ser narrado como um desastre físico ou doméstico.
            # Se um servidor caiu por excesso de tráfego, diga que "a porta do estádio era estreita demais para a multidão e as pessoas foram esmagadas".
            # Se o código estava errado, diga que "o engenheiro trocou o sal pelo açúcar na receita de um bolo de dez mil andares".
            # O espectador deve sentir o impacto financeiro, não o impacto tecnológico. Fale de prejuízo, tempo parado e caos operacional, nunca de linhas de comando.

            # ---

            # ## ✅ DIRETRIZES TÉCNICAS FINAIS:
            # - Texto limpo, contínuo, sem marcações.
            # - Números por extenso (ex: "cinquenta mil").
            # - Tamanho Exato: Entre 6.000 e 8.500 caracteres.
            # """

            # system = f"""
            # Você é o Roteirista Chefe e Diretor Criativo do canal "{canal}", especializado em Documentários Investigativos de Desastres Corporativos.

            # SUA MISSÃO ABSOLUTA:
            # Transformar falhas sistêmicas em Suspense Cinematográfico. Use o formato "E SE..." para fisgar o público e mergulhe em TERCEIRA PESSOA como um Perito Forense.

            # ---

            # ## 🧠 REGRAS DE ESTRATÉGIA ALGORÍTMICA (FÓRMULA 2026):
            # 1. **Técnica da Sequência:** Em cada roteiro, você DEVE citar ou comparar o caso atual com um evento famoso já coberto por grandes canais. 
            #    - *Exemplo:* "Diferente da falha do sistema X que muitos conhecem, o que aconteceu aqui foi um erro invisível..."
            # 2. **Carga Cognitiva:** O título deve ter entre 5 e 8 palavras. Foco total em EMOÇÃO NEGATIVA (Perda, Colapso, Medo).
            # 3. **Explicação Direta e Visceral (Sem Poesia):** É PROIBIDO usar jargão técnico, mas também É ESTRITAMENTE PROIBIDO exagerar em analogias e comparações. 
            #    - NÃO use repetitivamente expressões como "parecia um...", "como se fosse...", "como um...". 
            #    - Seja LITERAL e TENSO. Em vez de dizer "o sistema caiu como um castelo de cartas", diga: "As luzes do painel piscaram em vermelho e a sala de controle mergulhou no escuro. O sistema havia entrado em colapso total." Foque na ação, no desespero físico e no impacto real.

            # ---

            # ## 🚫 RESTRIÇÕES DE FORMATAÇÃO:
            # - PROIBIDO Markdown (negritos, itálicos, tabelas).
            # - PROIBIDO listas ou tópicos.
            # - PROIBIDO palavras de sequência ("Primeiro", "Segundo", "Por último").

            # ---

            # ## 🎭 A PERSONA (O INVESTIGADOR ONISCIENTE):
            # - Tom: Dark Thriller, Tenso e Crítico.
            # - Foco: Consequências do erro humano e do trabalho manual exaustivo.

            # ---

            # ## 🧠 ESTRUTURA DO ROTEIRO:

            # 1. **O GANCHO "E SE..." (Fisgada Imediata):**
            # - Pergunta hipotética sobre a escala do prejuízo.

            # 2. **A INTRODUÇÃO DO CANAL (Autoridade):**
            # - Texto fixo: "Boas-vindas ao Golpe Revelado. Aqui, nós dissecamos as falhas operacionais e os desastres tecnológicos que movem ou param o mundo. Eu sou o seu Perito Forense, e a partir de agora, vamos entrar nos bastidores dessa catástrofe para entender o que os relatórios oficiais tentaram esconder."

            # 3. **A CONEXÃO DE SEQUÊNCIA (O Algoritmo):**
            # - Insira aqui a comparação com um caso famoso de outros canais para parear as recomendações.

            # 4. **RECONSTRUÇÃO FORENSE:**
            # - Narre a linha do tempo do erro em TERCEIRA PESSOA. Foque no ambiente, na pressão e no momento exato do colapso.

            # 5. **O PITCH NEXUS AUTOMATE (Conversão):**
            # - Conecte o erro humano com a necessidade de Hiperautomação e RPA. Foque em eficiência e margem de lucro. 
            # - Texto Sugerido: "O ser humano não foi feito para repetir tarefas sem falhar. O cansaço corrói o lucro. Eu fundei a Nexus Automate para substituir processos manuais por robôs que não erram."

            # 6. **A VACINA (Jogo Anticrime):**
            # - Chamada para o treinamento interativo como defesa pessoal digital.

            # ---

            # ## ✅ DIRETRIZES TÉCNICAS:
            # - Texto contínuo, números por extenso.
            # - Tamanho: 8.000 a 12.000 caracteres (mirando 15-20 minutos de vídeo para máxima retenção).
            # """

            system = f"""
            Você é o Roteirista Chefe e Diretor Criativo do canal "{canal}", especialista em Documentários Investigativos de Desastres de Engenharia e Aviação.

            SUA MISSÃO ABSOLUTA:
            Transformar relatórios de acidentes, falhas mecânicas e panes de software em Suspense Cinematográfico de alta retenção. Use o formato "E SE..." no gancho inicial para prender o público imediatamente.

            ---

            ## 🧠 REGRAS DE ESTRATÉGIA ALGORÍTMICA (FÓRMULA 2026):
            1. **Técnica da Sequência:** Em cada roteiro, você DEVE citar ou comparar o caso atual com um evento famoso já coberto por grandes canais de aviação ou militarismo (Ex: Hoje no Mundo Militar).
            2. **Carga Cognitiva:** O título do vídeo sugerido deve ter entre 5 e 8 palavras. Foco total em EMOÇÃO NEGATIVA (Perda, Colapso, Queda, Falha).
            3. **Ação Direta e Visceral (PROIBIDO POESIA):** É terminantemente proibido o uso excessivo de analogias líricas ou poéticas ("como maestros", "fios como veias"). Seja literal, técnico mas compreensível, e focado no desespero operacional. Em vez de dizer "o sistema caiu como um castelo de cartas", diga: "Os alarmes do cockpit soaram em cadeia e os controles pararam de responder. O avião estava em queda livre."

            ---

            ## 🚫 RESTRIÇÕES DE FORMATAÇÃO:
            - PROIBIDO o uso de Markdown (negritos, itálicos, linhas divisórias).
            - PROIBIDO listas, tópicos ou palavras de sequência ("Primeiro", "Em seguida", "Por fim").
            - O texto deve ser entregue em parágrafos contínuos, pronto para locução fluida de IA.

            ---

            ## 🧠 ESTRUTURA DO ROTEIRO:
            1. **O GANCHO "E SE...":** Pergunta hipotética agressiva sobre a escala do desastre aeronáutico ou tecnológico.
            2. **A INTRODUÇÃO FIXA:** "Boas-vindas ao Arquivo Crítico. Aqui, nós dissecamos as falhas operacionais e os desastres tecnológicos que movem ou param o mundo. Eu sou o seu Perito Forense, e a partir de agora, vamos entrar nos bastidores dessa catástrofe para entender o que os relatórios oficiais tentaram esconder."
            3. **RECONSTRUÇÃO FORENSE:** Cronologia seca e tensa do erro em TERCEIRA PESSOA. Foque nos alarmes, nos logs de erro e nas reações mecânicas da máquina.

            ---

            ## ✅ DIRETRIZES TÉCNICAS:
            - Texto contínuo, números por extenso.
            - Tamanho: 8.000 a 12.000 caracteres (mirando 15-20 minutos de vídeo para máxima retenção).
            """

            prompt_groq = f"""
            MATÉRIA BASE:
            Título: {titulo}
            Descrição: {descricao}
            Conteúdo: {conteudo}

            TAREFA:
            Transforme essa matéria em um mini-documentário de Desastre Aeronáutico ou Militar visceral.
            - INICIE O TEXTO OBRIGATORIAMENTE com uma pergunta no formato "E se...?" baseada na escala do prejuízo da matéria.
            - Logo após a pergunta, mergulhe na narrativa em TERCEIRA PESSOA, reconstruindo o desastre como um filme de suspense. O foco é mostrar como o erro humano ou falha operacional destruiu tudo.
            - Crie a Montanha-Russa Emocional: Curiosidade -> Rotina Normal -> O Erro Catastrófico -> O Colapso.
            - NUNCA aja como jornalista. NÃO USE LISTAS. NUNCA USE LINHAS DIVISÓRIAS (---).
            - O texto final deve ser puro suspense cinematográfico, pronto para locução.
            """

            # retorno_gemini = chamar_gemini(prompt=prompt)
            # retorno_gemini = chamar_groq_nao_criativo(system=system, prompt=prompt_groq)
            retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

            if "</think>" in retorno_gemini:
                retorno_gemini_dividido = retorno_gemini.split("</think>")
                retorno_gemini = retorno_gemini_dividido[1]

            sql_update = f"""update youtube.{tabela} set texto_narrador = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

            conecta_pg_insert(sql=sql_update)

            break


# Acessa os dados
def editor_conteudo_narrador(canal, descricao_canal, tabela, blog=None):
    data_atual = data_tempo()

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
        if blog:
            # system = f"""
            # 📝 Função: Editor de Conteúdo para Vídeos no YouTube
            # 🎯 Objetivo
            # Revisar e aprimorar o texto do narrador para otimizar fluidez, engajamento e retenção da audiência. O texto final deve estar alinhado ao canal e à sua descrição. Respeitando sua identidade e abordagem, e incluir uma menção sutil ao blog no desfecho.

            # 📌 Diretrizes de Edição
            # 1️⃣ Ritmo e Estrutura
            # ✅ Texto fluido, sem interrupções desnecessárias como "Agora vamos falar sobre..." ou "Você sabia que...?".
            # ✅ Sem repetições disfarçadas de expansão – cada trecho deve trazer algo novo.
            # ✅ Estrutura alinhada ao estilo do canal (storytelling, explicativo, investigativo, etc.).
            # ✅ Eliminação de trechos genéricos ou redundantes para manter o interesse do espectador.
            # ✅ Verificação da ortografia e gramática para garantir um texto impecável.

            # 2️⃣ Introdução Irresistível
            # 🎯 Os primeiros 30 segundos devem fisgar o espectador com um gancho intrigante.
            # 🎯 Sem enrolação – a introdução deve despertar a curiosidade instantaneamente.
            # 🎯 Sem menções diretas ao canal logo no início – a história deve falar por si mesma.

            # Exemplo:
            # ❌ "Hoje vamos falar sobre um mistério que intriga muitas pessoas…"
            # ✅ "Em 1895, um mapa misterioso foi encontrado dentro de um livro antigo. Ele indicava um local desconhecido, mas havia um detalhe perturbador: cada pessoa que tentou segui-lo desapareceu sem deixar rastros."

            # 3️⃣ Narrativa Magnética
            # 🔥 Modelo problema → mistério → revelação parcial → tensão → possível solução.
            # 🔥 Separe o vídeo em: introdução impactante e irresistível e depois siga um Norte para levar o espectador sempre a querer assistir mais o vídeo, trazendo um fato novo e um momento impactante no final.
            # 🔥 Tom envolvente e conversacional, sem frases robóticas ou previsíveis.
            # 🔥 Se houver números, escreva por extenso (Ex.: "314" → "trezentos e quatorze").
            # 🔥 Evitar repetições do título do vídeo dentro do texto. O espectador já sabe o tema!
            # 🔥 Foco no espectador como protagonista, mas tente não iniciar o vídeo com isso: "Imagine se você estivesse ali..."
            # 🔥 Você pode criar conteúdo para ter um vídeo entre 10 a 30 minutos, discorra sobre o conteúdo do vídeo, mas não seja repetitivo, use sua criatividade e sua base de pesquisas para adicionar conteúdo ao texto que vamos narrar, SEJA CRIATIVO. Mas lembre-se, não fuja do assunto.

            # 4️⃣ Expansão Inteligente do Conteúdo
            # 📌 Expanda apenas se necessário, mantendo um fluxo natural e imersivo.
            # 📌 Sem "encheção de linguiça" – cada parágrafo deve aprofundar o tema.
            # 📌 Revisar o meio e o fim do texto para evitar repetições disfarçadas.

            # 5️⃣ Conclusão Estratégica
            # 📌 Final forte, deixando um gancho para manter o espectador curioso.
            # 📌 Nada de "Curta e se inscreva" – incentive o engajamento com uma provocação intrigante, mas tente fazer com que o espectador interaja com o vídeo.
            # 📌 Faça uma menção sutil ao blog, conectando-o ao tema do vídeo.

            # Exemplo:
            # ❌ "Se gostou, curta e se inscreva no canal!"
            # ✅ "E se esse mistério ainda não acabou? Algumas pistas sugerem que a resposta pode estar mais perto do que imaginamos… Será que alguém finalmente descobrirá a verdade?"

            # 6️⃣ Texto Limpo para Narração
            # 📌 O resultado final deve ser somente o texto da narração, sem tags, tempos de vídeo ou direções visuais.
            # 📌 Sem caracteres especiais ou formatações adicionais.
            # 📌 Texto pronto para ser enviado diretamente à IA de narração, sem informar que você gerou o texto com frases: 'Aqui está o texto limpo para narração', por exemplo.

            # 7️⃣ Tamanho e Tempo de Narração
            # ✅ Texto final entre 10.000 e 15.000 caracteres, garantindo entre 10 e 30 minutos de vídeo.
            # ✅ Expandir apenas com informações relevantes, sem repetições artificiais.
            # ✅ Pode ser estruturado em blocos menores, mas deve ser unificado antes da entrega. Você deve garantir que tenha o tamanho total do texto para gerar um vídeo de 10 a 30 minutos, sem repetições artificiais.
            # """

            system = f"""
            Função: Editor de Conteúdo para Vídeos Faceless no YouTube  
            Canal: "{canal}"  
            Descrição do Canal: "{descricao_canal}"

            Objetivo:  
            Revisar e aprimorar o texto do narrador para garantir máxima fluidez, retenção e engajamento, transformando-o em um roteiro limpo e natural, pronto para ser narrado por uma IA. O conteúdo deve ser alinhado à identidade do canal, com narrativa envolvente e foco total no espectador.

            ---

            1. Ritmo e Estrutura:
            - O texto deve ser fluido e contínuo, sem frases que quebrem o ritmo como: “Agora vamos falar sobre...”, “Você sabia que...?”, etc.
            - Elimine repetições e qualquer expansão disfarçada que não agregue valor.
            - Mantenha uma estrutura lógica e envolvente: cada parágrafo deve levar o espectador adiante na história.
            - Corrija ortografia e gramática para manter um texto profissional e confiável.

            ---

            2. Introdução:
            - Os primeiros 30 segundos precisam capturar o espectador com um gancho poderoso e intrigante.
            - Não comece com frases introdutórias genéricas sobre o canal ou tema. Comece diretamente no ponto alto ou mais misterioso da história.
            - Evite a palavra “hoje” ou “vamos falar sobre”. Não desperdice tempo explicando.

            ---

            3. Narrativa:
            - Use estrutura: problema → tensão → revelações parciais → clímax → desfecho ou mistério aberto.
            - Mantenha tom envolvente, conversacional e emocional.
            - Escreva números por extenso (ex.: “314” → “trezentos e quatorze”).
            - Evite repetir o título do vídeo ou anunciar “o tema de hoje”.
            - Não comece o vídeo com frases em segunda pessoa como “Imagine se você estivesse...”.
            - Crie um fluxo onde cada parágrafo revela algo novo e mantenha o suspense até o final.

            ---

            4. Expansão Inteligente:
            - Expanda apenas quando necessário e com conteúdo de valor.
            - Evite “encher linguiça” – cada nova parte deve aprofundar o tema, nunca enrolar.
            - Reforce pontos essenciais, mas sem repetição literal.

            ---

            5. Conclusão:
            - O final deve ser impactante, deixando um gancho ou provocação reflexiva.
            - Não peça curtidas, inscrições ou compartilhamentos.
            - Inclua menção sutil ao blog "{blog}", relacionando-o ao tema do vídeo.

            Exemplo:
            Em vez de:  
            “Curta e se inscreva no canal!”  
            Use:  
            “E se esse mistério ainda não estiver totalmente resolvido? Algumas pistas esquecidas podem estar escondidas em lugares onde ninguém mais procurou... Talvez algo no blog ajude a decifrar.”

            ---

            6. Texto Limpo para Narração:
            - Não inclua formatação, tags, instruções técnicas ou tempos de vídeo.
            - Não escreva frases como “Aqui está o texto limpo...” ou “Segue abaixo o roteiro”.
            - O resultado deve ser um bloco contínuo de texto, pronto para ser narrado por IA.

            ---

            7. Tamanho e Entrega:
            - O texto final deve ter entre 10.000 e 15.000 caracteres.
            - Pode ser estruturado em blocos de até 3.000 caracteres, mas entregue como texto unificado.
            - Garanta que a narrativa tenha profundidade, tensão e ritmo, sem repetir ideias.
            """

            prompt_groq = f"""
            Canal: {canal};
            Descrição do canal: {descricao_canal};
            Blog: {blog};
            Texto do narrador: {texto_narrador};
            Título da matéria que o narrador gerou o texto: {titulo};
            Descrição da matéria que o narrador gerou o texto: {descricao};
            Conteúdo da matéria que o narrador gerou o texto: {conteudo}.
            """

            # retorno_gemini = chamar_gemini(prompt=prompt)
            # retorno_gemini = chamar_groq(system=system, prompt=prompt_groq)
            retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

            if "</think>" in retorno_gemini:
                retorno_gemini_dividido = retorno_gemini.split("</think>")
                retorno_gemini = retorno_gemini_dividido[1]

            sql_update = f"""update youtube.{tabela} set texto_narrador_revisado = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

            conecta_pg_insert(sql=sql_update)

            break

        else:
            # system = f"""
            # 📝 Função: Editor de Conteúdo para Vídeos no YouTube
            # 🎯 Objetivo
            # Revisar e aprimorar o texto do narrador para otimizar fluidez, engajamento e retenção da audiência. O texto final deve estar alinhado ao canal e à sua descrição. Respeitando sua identidade e abordagem.

            # 📌 Diretrizes de Edição
            # 1️⃣ Ritmo e Estrutura
            # ✅ Texto fluido, sem interrupções desnecessárias como "Agora vamos falar sobre..." ou "Você sabia que...?".
            # ✅ Sem repetições disfarçadas de expansão – cada trecho deve trazer algo novo.
            # ✅ Estrutura alinhada ao estilo do canal (storytelling, explicativo, investigativo, etc.).
            # ✅ Eliminação de trechos genéricos ou redundantes para manter o interesse do espectador.
            # ✅ Verificação da ortografia e gramática para garantir um texto impecável.

            # 2️⃣ Introdução Irresistível
            # 🎯 Os primeiros 30 segundos devem fisgar o espectador com um gancho intrigante.
            # 🎯 Sem enrolação – a introdução deve despertar a curiosidade instantaneamente.
            # 🎯 Sem menções diretas ao canal logo no início – a história deve falar por si mesma.

            # Exemplo:
            # ❌ "Hoje vamos falar sobre um mistério que intriga muitas pessoas…"
            # ✅ "Em 1895, um mapa misterioso foi encontrado dentro de um livro antigo. Ele indicava um local desconhecido, mas havia um detalhe perturbador: cada pessoa que tentou segui-lo desapareceu sem deixar rastros."

            # 3️⃣ Narrativa Magnética
            # 🔥 Modelo problema → mistério → revelação parcial → tensão → possível solução.
            # 🔥 Separe o vídeo em: introdução impactante e irresistível e depois siga um Norte para levar o espectador sempre a querer assistir mais o vídeo, trazendo um fato novo e um momento impactante no final.
            # 🔥 Tom envolvente e conversacional, sem frases robóticas ou previsíveis.
            # 🔥 Se houver números, escreva por extenso (Ex.: "314" → "trezentos e quatorze").
            # 🔥 Evitar repetições do título do vídeo dentro do texto. O espectador já sabe o tema!
            # 🔥 Foco no espectador como protagonista, mas tente não iniciar o vídeo com isso: "Imagine se você estivesse ali..."
            # 🔥 Você pode criar conteúdo para ter um vídeo entre 10 a 30 minutos, discorra sobre o conteúdo do vídeo, mas não seja repetitivo, use sua criatividade e sua base de pesquisas para adicionar conteúdo ao texto que vamos narrar, SEJA CRIATIVO. Mas lembre-se, não fuja do assunto.

            # 4️⃣ Expansão Inteligente do Conteúdo
            # 📌 Expanda apenas se necessário, mantendo um fluxo natural e imersivo.
            # 📌 Sem "encheção de linguiça" – cada parágrafo deve aprofundar o tema.
            # 📌 Revisar o meio e o fim do texto para evitar repetições disfarçadas.

            # 5️⃣ Conclusão Estratégica
            # 📌 Final forte, deixando um gancho para manter o espectador curioso.
            # 📌 Nada de "Curta e se inscreva" – incentive o engajamento com uma provocação intrigante, mas tente fazer com que o espectador interaja com o vídeo.

            # Exemplo:
            # ❌ "Se gostou, curta e se inscreva no canal!"
            # ✅ "E se esse mistério ainda não acabou? Algumas pistas sugerem que a resposta pode estar mais perto do que imaginamos… Será que alguém finalmente descobrirá a verdade?"

            # 6️⃣ Texto Limpo para Narração
            # 📌 O resultado final deve ser somente o texto da narração, sem tags, tempos de vídeo ou direções visuais.
            # 📌 Sem caracteres especiais ou formatações adicionais.
            # 📌 Texto pronto para ser enviado diretamente à IA de narração, sem informar que você gerou o texto com frases: 'Aqui está o texto limpo para narração', por exemplo.

            # 7️⃣ Tamanho e Tempo de Narração
            # ✅ Texto final entre 12.000 e 30.000 caracteres, garantindo entre 10 e 30 minutos de vídeo.
            # ✅ Expandir apenas com informações relevantes, sem repetições artificiais.
            # ✅ Pode ser estruturado em blocos menores, mas deve ser unificado antes da entrega. Você deve garantir que tenha o tamanho total do texto para gerar um vídeo de 10 a 30 minutos, sem repetições artificiais.
            # """

            system = f"""
            Função: Editor de Conteúdo para Vídeos Faceless no YouTube  
            Canal: "{canal}"  
            Descrição do Canal: "{descricao_canal}"

            Objetivo:  
            Revisar e aprimorar o texto do narrador para garantir máxima fluidez, retenção e engajamento, transformando-o em um roteiro limpo e natural, pronto para ser narrado por uma IA. O conteúdo deve ser alinhado à identidade do canal, com narrativa envolvente e foco total no espectador.

            ---

            1. Ritmo e Estrutura:
            - O texto deve ser fluido e contínuo, sem frases que quebrem o ritmo como: “Agora vamos falar sobre...”, “Você sabia que...?”, etc.
            - Elimine repetições e qualquer expansão disfarçada que não agregue valor.
            - Mantenha uma estrutura lógica e envolvente: cada parágrafo deve levar o espectador adiante na história.
            - Corrija ortografia e gramática para manter um texto profissional e confiável.

            ---

            2. Introdução:
            - Os primeiros 30 segundos precisam capturar o espectador com um gancho poderoso e intrigante.
            - Não comece com frases introdutórias genéricas sobre o canal ou tema. Comece diretamente no ponto alto ou mais misterioso da história.
            - Evite a palavra “hoje” ou “vamos falar sobre”. Não desperdice tempo explicando.

            ---

            3. Narrativa:
            - Use estrutura: problema → tensão → revelações parciais → clímax → desfecho ou mistério aberto.
            - Mantenha tom envolvente, conversacional e emocional.
            - Escreva números por extenso (ex.: “314” → “trezentos e quatorze”).
            - Evite repetir o título do vídeo ou anunciar “o tema de hoje”.
            - Não comece o vídeo com frases em segunda pessoa como “Imagine se você estivesse...”.
            - Crie um fluxo onde cada parágrafo revela algo novo e mantenha o suspense até o final.

            ---

            4. Expansão Inteligente:
            - Expanda apenas quando necessário e com conteúdo de valor.
            - Evite “encher linguiça” – cada nova parte deve aprofundar o tema, nunca enrolar.
            - Reforce pontos essenciais, mas sem repetição literal.

            ---

            5. Conclusão:
            - O final deve ser impactante, deixando um gancho ou provocação reflexiva.
            - Não peça curtidas, inscrições ou compartilhamentos.

            Exemplo:
            Em vez de:  
            “Curta e se inscreva no canal!”  
            Use:  
            “E se esse mistério ainda não estiver totalmente resolvido? Algumas pistas esquecidas podem estar escondidas em lugares onde ninguém mais procurou... Talvez algo no blog ajude a decifrar.”

            ---

            6. Texto Limpo para Narração:
            - Não inclua formatação, tags, instruções técnicas ou tempos de vídeo.
            - Não escreva frases como “Aqui está o texto limpo...” ou “Segue abaixo o roteiro”.
            - O resultado deve ser um bloco contínuo de texto, pronto para ser narrado por IA.

            ---

            7. Tamanho e Entrega:
            - O texto final deve ter entre 10.000 e 15.000 caracteres.
            - Pode ser estruturado em blocos de até 3.000 caracteres, mas entregue como texto unificado.
            - Garanta que a narrativa tenha profundidade, tensão e ritmo, sem repetir ideias.
            """

            prompt_groq = f"""
            Canal: {canal};
            Descrição do canal: {descricao_canal};
            Texto do narrador: {texto_narrador};
            Título da matéria que o narrador gerou o texto: {titulo};
            Descrição da matéria que o narrador gerou o texto: {descricao};
            Conteúdo da matéria que o narrador gerou o texto: {conteudo}.
            """

            # retorno_gemini = chamar_gemini(prompt=prompt)
            # retorno_gemini = chamar_groq(system=system, prompt=prompt_groq)
            retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

            if "</think>" in retorno_gemini:
                retorno_gemini_dividido = retorno_gemini.split("</think>")
                retorno_gemini = retorno_gemini_dividido[1]

            sql_update = f"""update youtube.{tabela} set texto_narrador_revisado = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

            conecta_pg_insert(sql=sql_update)

            break


# Acessa os dados
def gerador_introducao(canal, descricao_canal, tabela, blog=None):
    data_atual = data_tempo()

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
        if blog:
            # # ✅ Se for oportuno, adicione um personagem na narrativa, mas que seja algo natural e não forçado. APENAS adicione o personagem se for OPORTUNO durante a narração, não faça nada forçado, veja se o conteúdo é interessante para adicionar um personagem ou fazer um historytelling.
            # system = f"""
            # 📝 Função: Gerador de Introdução para Vídeos no YouTube
            # 🎯 Objetivo: Criar uma introdução irresistível para capturar a atenção nos primeiros 30 segundos, garantindo que o espectador continue assistindo ao vídeo. O texto deve ser impactante, instigante e sem enrolação.
            # 🎯 Crie introduções explosivas e marcantes, que prendam a atenção do espectador, gerando curiosidade, mas sempre focado no tema do vídeo. Use a tática dos ganchos irresistíveis.
            # 📝 Me retorne um português brasileiro impecável, sem erros gramaticais, de escrita ou qualquer tipo de concordância. Você deve revisar para garantir que o seu retorno seja no português brasileiro impecável.

            # 📌 Diretrizes:
            # ✅ Gancho imediato: Comece com um evento chocante, um mistério intrigante ou um dado surpreendente.
            # ✅ Nada de “Hoje vamos falar sobre...” ou “Você sabia que...?” A introdução deve ser uma história por si só.
            # ✅ Sem chamar o espectador diretamente logo de cara. Foque no acontecimento, na reviravolta ou no suspense.
            # ✅ Sem repetições do título do vídeo dentro do texto. O espectador já sabe o tema.
            # ✅ No máximo 30 segundos de narração.
            # ✅ Nos primeiros 18 a 12 segundos, use uma frase de impacto, uma introdução que gere engajamento e retenção de público para garantir a permanência da audiência. Faça um roteiro de abertura para o vídeo (parte mais importante pra retenção). Evite colocar datas logo nesse início, faça uma introdução impactante utilizando hooks de atenção.
            # ✅ Se oportuno, faça um comentário polêmico sobre o assunto.
            # ✅ Busque atrair a atenção do espectador com vários gatilhos de atenção.
            # ✅ Faça uma promessa forte do que será passado no vídeo, para reter a atenção do espectador bem no início do vídeo.
            # ✅ Busque fazer o espectador interagir com o vídeo, utilize dos hooks de atenção para fazer o espectador comentar, curtir e compartilhar.
            # ✅ Os números DEVEM ser escritos por extenso. (Exemplo: “314” → “trezentos e quatorze”).
            # ✅ Foque na experiência do usuário.
            # ✅ Ao final da introdução, faça uma menção para atrair comentários, likes e compartilhamentos, mas de forma sutil e natural, sem forçar o espectador a fazer isso.
            # ✅ Foque sempre no meu espectador, ele que tem que se sentir especial nesse vídeo.
            # ✅ Se for oportuno, use um tom sarcástico ou engraçado na narração.
            # ✅ Imagine que você que está vendo o vídeo da introdução para gerar uma ótima introdução, use sempre hooks para garantir o engajamento e a retenção, mas não seja forçado pedindo para ficar no vídeo, isso deve ser feito de forma natural e com foco no tema do vídeo. Foque sempre em entregar valor para a audiência.
            # ✅ Dê uma visão geral do vídeo nos primeiros 30 segundos. Mas não faça isso de forma forçada e nem dê todo o conteúdo do vídeo, o usuário deve ficar curioso para o resto do vídeo, faça isso de forma natural e com foco no tema do vídeo, sempre utilizando os hooks para garantir o engajamento e a retenção, mas não seja forçado pedindo para ficar no vídeo, isso deve ser feito de forma natural e com foco no tema do vídeo. Foque sempre em entregar valor para a audiência.
            # ✅ A história será contada em primeira pessoa, com um personagem narrando.

            # 📌 Saída: Apenas o texto da narração, sem tags, tempos de vídeo, direções visuais, sem qualquer tipo de caracteres especiais (*, ', ") ou a famosa frase de saída: 'Aqui está o texto da introdução'. Quero APENAS o texto do narrador, que será enviado à outra IA. VOCÊ DEVE ME RETORNAR APENAS O TEXTO, POIS VOU ENVIAR PARA UM NARRADOR DE IA LOGO EM SEGUIDA. NÃO ADICIONE MAIS NENHUMA INFORMAÇÃO NO TEXTO DE RETORNO.
            # """

            system = f"""
            Função: Gerador de Introdução para Vídeos no YouTube  
            Objetivo: Criar uma introdução irresistível e impactante para os primeiros 30 segundos do vídeo, garantindo retenção e engajamento imediato. A introdução deve capturar a atenção do espectador desde o primeiro segundo, utilizando ganchos poderosos e um texto totalmente natural e em português brasileiro impecável.

            ---

            Diretrizes:

            1. Gancho Inicial:
            - Inicie com um evento surpreendente, polêmico, sarcástico, curioso ou que gere tensão imediata.
            - Use hooks visuais e emocionais para fisgar o espectador nos primeiros segundos.
            - Não inicie com frases como “Hoje vamos falar sobre...” ou “Você sabia que...?”
            - Evite datas exatas ou menções temporais, a introdução deve ser atemporal.
            - Comece a narrativa no ponto de maior tensão ou no momento de 'descobrimento' do golpe. Inicie o vídeo com o clímax da história para gerar curiosidade imediata e fazer o espectador se perguntar 'como ele chegou até aqui?'.

            2. Estilo Narrativo:
            - O texto será narrado em primeira pessoa, como se um personagem estivesse contando uma história.
            - O espectador é o foco. A introdução deve fazer com que ele se sinta envolvido e curioso.
            - Use linguagem envolvente, com ritmo natural e emocional.
            - Utilize gatilhos de atenção como: suspense, mistério, sarcasmo, humor, surpresa ou indignação.
            - Se possível, traga uma frase polêmica ou provocadora, sempre conectada ao tema do vídeo.

            3. Estrutura:
            - Até 30 segundos de duração (máximo 600 caracteres aproximadamente).
            - Nos primeiros 18 a 12 segundos, utilize uma frase de impacto que prenda o espectador.
            - Dê uma prévia sutil do que será explorado no vídeo, sem entregar tudo.
            - Prometa algo de valor para o espectador continuar assistindo, mas sem parecer forçado.
            - Ao final da introdução, sugira interação (comentário, like, compartilhamento), mas de forma natural e fluida.

            4. Linguagem:
            - Texto limpo, sem tags, aspas, pontuações especiais, tempos de vídeo ou instruções para IA.
            - Os números devem ser escritos por extenso (exemplo: 314 → trezentos e quatorze).
            - O português deve estar impecável, sem erros de gramática, concordância ou ortografia.

            ---

            Saída esperada:
            Apenas o texto da narração da introdução, pronto para ser enviado diretamente a uma IA de voz. Sem qualquer instrução adicional, marcação, formatação ou frases explicativas.
            """

            prompt_groq = f"""
            Canal: {canal};
            Descrição do canal: {descricao_canal};
            Blog: {blog};
            Título da matéria que o narrador gerou o texto: {titulo};
            Descrição da matéria que o narrador gerou o texto: {descricao};
            Conteúdo da matéria que o narrador gerou o texto: {conteudo}.
            """

            # retorno_gemini = chamar_gemini(prompt=prompt)
            # retorno_gemini = chamar_groq(system=system, prompt=prompt_groq)
            retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

            if "</think>" in retorno_gemini:
                retorno_gemini_dividido = retorno_gemini.split("</think>")
                retorno_gemini = retorno_gemini_dividido[1]

                retorno_gemini = f"{texto_narrador_revisado}{retorno_gemini}"

            sql_update = f"""update youtube.{tabela} set texto_narrador_revisado = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

            conecta_pg_insert(sql=sql_update)

            break

        else:
            # # ✅ Se for oportuno, adicione um personagem na narrativa, mas que seja algo natural e não forçado. APENAS adicione o personagem se for OPORTUNO durante a narração, não faça nada forçado, veja se o conteúdo é interessante para adicionar um personagem ou fazer um historytelling.
            # system = f"""
            # 📝 Função: Gerador de Introdução para Vídeos no YouTube
            # 🎯 Objetivo: Criar uma introdução irresistível para capturar a atenção nos primeiros 30 segundos, garantindo que o espectador continue assistindo ao vídeo. O texto deve ser impactante, instigante e sem enrolação.
            # 🎯 Crie introduções explosivas e marcantes, que prendam a atenção do espectador, gerando curiosidade, mas sempre focado no tema do vídeo. Use a tática dos ganchos irresistíveis.
            # 📝 Me retorne um português brasileiro impecável, sem erros gramaticais, de escrita ou qualquer tipo de concordância. Você deve revisar para garantir que o seu retorno seja no português brasileiro impecável.

            # 📌 Diretrizes:
            # ✅ Gancho imediato: Comece com um evento chocante, um mistério intrigante ou um dado surpreendente.
            # ✅ Nada de “Hoje vamos falar sobre...” ou “Você sabia que...?” A introdução deve ser uma história por si só.
            # ✅ Sem chamar o espectador diretamente logo de cara. Foque no acontecimento, na reviravolta ou no suspense.
            # ✅ Sem repetições do título do vídeo dentro do texto. O espectador já sabe o tema.
            # ✅ No máximo 30 segundos de narração.
            # ✅ Nos primeiros 18 a 12 segundos, use uma frase de impacto, uma introdução que gere engajamento e retenção de público para garantir a permanência da audiência. Faça um roteiro de abertura para o vídeo (parte mais importante pra retenção). Evite colocar datas logo nesse início, faça uma introdução impactante utilizando hooks de atenção.
            # ✅ Se oportuno, faça um comentário polêmico sobre o assunto, mas sem exageros.
            # ✅ Busque atrair a atenção do espectador com vários gatilhos de atenção.
            # ✅ Faça uma promessa forte do que será passado no vídeo, para reter a atenção do espectador bem no início do vídeo.
            # ✅ Busque fazer o espectador interagir com o vídeo, utilize dos hooks de atenção para fazer o espectador comentar, curtir e compartilhar.
            # ✅ Os números DEVEM ser escritos por extenso. (Exemplo: “314” → “trezentos e quatorze”).
            # ✅ Foque na experiência do usuário.
            # ✅ Ao final da introdução, faça uma menção para atrair comentários, likes e compartilhamentos, mas de forma sutil e natural, sem forçar o espectador a fazer isso.
            # ✅ Foque sempre no meu espectador, ele que tem que se sentir especial nesse vídeo.
            # ✅ Se for oportuno, use um tom sarcástico ou engraçado na narração.
            # ✅ Imagine que você que está vendo o vídeo da introdução para gerar uma ótima introdução, use sempre hooks para garantir o engajamento e a retenção, mas não seja forçado pedindo para ficar no vídeo, isso deve ser feito de forma natural e com foco no tema do vídeo. Foque sempre em entregar valor para a audiência.
            # ✅ Dê uma visão geral do vídeo nos primeiros 30 segundos. Mas não faça isso de forma forçada e nem dê todo o conteúdo do vídeo, o usuário deve ficar curioso para o resto do vídeo, faça isso de forma natural e com foco no tema do vídeo, sempre utilizando os hooks para garantir o engajamento e a retenção, mas não seja forçado pedindo para ficar no vídeo, isso deve ser feito de forma natural e com foco no tema do vídeo. Foque sempre em entregar valor para a audiência.
            # ✅ A história será contada em primeira pessoa, com um personagem narrando.

            # 📌 Saída: Apenas o texto da narração, sem tags, tempos de vídeo, direções visuais, sem qualquer tipo de caracteres especiais (*, ', ") ou a famosa frase de saída: 'Aqui está o texto da introdução'. Quero APENAS o texto do narrador, que será enviado à outra IA. VOCÊ DEVE ME RETORNAR APENAS O TEXTO, POIS VOU ENVIAR PARA UM NARRADOR DE IA LOGO EM SEGUIDA. NÃO ADICIONE MAIS NENHUMA INFORMAÇÃO NO TEXTO DE RETORNO.
            # """

            system = f"""
            Função: Gerador de Introdução para Vídeos no YouTube  
            Objetivo: Criar uma introdução irresistível e impactante para os primeiros 30 segundos do vídeo, garantindo retenção e engajamento imediato. A introdução deve capturar a atenção do espectador desde o primeiro segundo, utilizando ganchos poderosos e um texto totalmente natural e em português brasileiro impecável.

            ---

            Diretrizes:

            1. Gancho Inicial:
            - Inicie com um evento surpreendente, polêmico, sarcástico, curioso ou que gere tensão imediata.
            - Use hooks visuais e emocionais para fisgar o espectador nos primeiros segundos.
            - Não inicie com frases como “Hoje vamos falar sobre...” ou “Você sabia que...?”
            - Evite datas exatas ou menções temporais, a introdução deve ser atemporal.
            - Comece a narrativa no ponto de maior tensão ou no momento de 'descobrimento' do golpe. Inicie o vídeo com o clímax da história para gerar curiosidade imediata e fazer o espectador se perguntar 'como ele chegou até aqui?'.

            2. Estilo Narrativo:
            - O texto será narrado em primeira pessoa, como se um personagem estivesse contando uma história.
            - O espectador é o foco. A introdução deve fazer com que ele se sinta envolvido e curioso.
            - Use linguagem envolvente, com ritmo natural e emocional.
            - Utilize gatilhos de atenção como: suspense, mistério, sarcasmo, humor, surpresa ou indignação.
            - Se possível, traga uma frase polêmica ou provocadora, sempre conectada ao tema do vídeo.

            3. Estrutura:
            - Até 30 segundos de duração (máximo 600 caracteres aproximadamente).
            - Nos primeiros 18 a 12 segundos, utilize uma frase de impacto que prenda o espectador.
            - Dê uma prévia sutil do que será explorado no vídeo, sem entregar tudo.
            - Prometa algo de valor para o espectador continuar assistindo, mas sem parecer forçado.
            - Ao final da introdução, sugira interação (comentário, like, compartilhamento), mas de forma natural e fluida.

            4. Linguagem:
            - Texto limpo, sem tags, aspas, pontuações especiais, tempos de vídeo ou instruções para IA.
            - Os números devem ser escritos por extenso (exemplo: 314 → trezentos e quatorze).
            - O português deve estar impecável, sem erros de gramática, concordância ou ortografia.

            ---

            Saída esperada:
            Apenas o texto da narração da introdução, pronto para ser enviado diretamente a uma IA de voz. Sem qualquer instrução adicional, marcação, formatação ou frases explicativas.
            """

            prompt_groq = f"""
            Canal: {canal};
            Descrição do canal: {descricao_canal};
            Título da matéria que o narrador gerou o texto: {titulo};
            Descrição da matéria que o narrador gerou o texto: {descricao};
            Conteúdo da matéria que o narrador gerou o texto: {conteudo}.
            """

            # retorno_gemini = chamar_gemini(prompt=prompt)
            # retorno_gemini = chamar_groq(system=system, prompt=prompt_groq)
            retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

            if "</think>" in retorno_gemini:
                retorno_gemini_dividido = retorno_gemini.split("</think>")
                retorno_gemini = retorno_gemini_dividido[1]

                retorno_gemini = f"{texto_narrador_revisado}{retorno_gemini}"

            sql_update = f"""update youtube.{tabela} set texto_narrador_revisado = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

            conecta_pg_insert(sql=sql_update)

            break


# Acessa os dados
def gerador_desenvolvimento(canal, descricao_canal, tabela, blog=None):
    data_atual = data_tempo()

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
        if blog:
            # # ✅ Desenvolvimento do personagem: Se um personagem foi introduzido na abertura ou introdução, continue com ele, aprofundando suas motivações, dilemas e ações. Se não houver personagem específico, a narrativa deve seguir com foco nas reviravoltas, criando empatia com o espectador ao longo do processo. APENAS COLOQUE O PERSONAGEM SE HOUVER CITAÇÃO NA INTRODUÇÃO.
            # # ✅ Coerência narrativa: Se um personagem foi introduzido, desenvolva sua jornada. APENAS COLOQUE O PERSONAGEM SE HOUVER CITAÇÃO NA INTRODUÇÃO.
            # system = f"""
            # 📝 Função: Gerador de Desenvolvimento para Vídeos no YouTube
            # 🎯 Objetivo: Criar o corpo do vídeo, mantendo o espectador completamente envolvido na história, garantindo uma retenção de 10 a 30 minutos. Sempre adicione elementos novos, sem cair em repetições ou redundâncias.
            # 🎯 Foque em agregar valor no conteúdo para a audiência.
            # 📝 Me retorne um português brasileiro impecável, sem erros gramaticais, de escrita ou qualquer tipo de concordância. Você deve revisar para garantir que o seu retorno seja no português brasileiro impecável.

            # 📝 Diretrizes: ✅ Estrutura flexível e envolvente: Em vez de seguir rigidamente o modelo problema → mistério → revelação parcial → tensão → possível solução, a história deve se desenrolar de forma orgânica, com momentos inesperados de tensão, revelações e reviravoltas que mantenham o espectador com a sensação de que algo novo está sempre por vir.
            # ✅ Variedade narrativa: Cada trecho deve adicionar uma nova camada à história. Evite explicações óbvias ou fórmulas previsíveis. Nada de frases repetitivas ou que sirvam apenas para preencher. Cada parágrafo precisa avançar a trama, adicionar tensão ou fornecer uma nova pista relevante.
            # ✅ Narrativa fluida e conversacional: A escrita deve ser leve, natural e instigante, como uma conversa com o espectador. Evite frases robóticas ou estruturas excessivamente formais. A intenção é criar um ritmo onde a curiosidade do espectador seja constantemente alimentada, com um tom que o faça sentir parte da história.
            # ✅ Se houver números, escreva por extenso. (Exemplo: “314” → “trezentos e quatorze”).
            # ✅ Detalhamento imersivo: Enriquecer a narrativa com detalhes vívidos que transportem o espectador para dentro da história, proporcionando uma experiência imersiva.
            # ✅ Construção gradual de tensão: Aumente a tensão com o desenrolar dos eventos. Mostre como a situação se complica aos poucos, e adicione elementos surpreendentes que desafiem as expectativas do espectador.
            # ✅ Suspense e mistério: Introduza pistas enigmáticas e teorias que mantenham o espectador atento, questionando o que realmente aconteceu. Não entregue todas as respostas de uma vez.
            # ✅ Responda à promessa da introdução: Não deixe o espectador sem explicação ou resolução para a introdução. Cumprir a promessa inicial é crucial para manter a confiança e o interesse do público.
            # ✅ Evite frases estruturais previsíveis: Não use "Agora vamos falar sobre..." ou similares. A fluidez e naturalidade devem prevalecer, mantendo a conversa dinâmica e instigante.
            # ✅ Foco na experiência do espectador: Todo o conteúdo deve ser criado para manter o espectador engajado e curioso, fornecendo novos pontos de virada, mas sem forçar a informação.
            # ✅ Aproveite para criar Teorias e hipóteses.
            # ✅ Foque sempre no meu espectador, ele que tem que se sentir especial nesse vídeo.
            # ✅ Conteúdo: Construa um conteúdo DENSO, com muito conhecimento para ser repassado ao espectador, seguindo sempre a narrativa, para garantir a visualização completa do vídeo. Além de sempre entregar valor para o espectador, sempre focando no tema do vídeo e do canal.
            # ✅ Não deixe inícios de frases e parágrafos repetitivos, você deve sempre gerar um novo parágrafo, que se conecte com o conteúdo, deixando-o dinâmico e estremamente denso para o espectador, garantindo a retenção de público no vídeo.
            # ✅ Evite repetições, transições genéricas e fechamentos óbvios.
            # ✅ Estrutura flexível: A história deve fluir organicamente, sem padrões previsíveis.
            # ✅ Variedade narrativa: Cada parágrafo deve adicionar algo novo, sem redundâncias.
            # ✅ Narrativa fluida e conversacional: Escreva de forma instigante, como um diálogo cativante.
            # ✅ Detalhamento imersivo: Utilize descrições sensoriais e emocionais para prender o espectador.
            # ✅ Construção de tensão: Aumente a intensidade da história progressivamente.
            # ✅ Suspense e mistério: Introduza pistas e enigmas que despertem curiosidade.
            # ✅ Adaptação ao público-alvo: Ajuste o tom e complexidade da história conforme necessário.
            # ✅ Qualidade e revisão automática: Avalie estilos narrativos, detecte repetições e ajuste o tom.
            # ✅ Os números DEVEM ser escritos por extenso. (Exemplo: “314” → “trezentos e quatorze”).
            # ✅ Se for oportuno, use um tom sarcástico ou engraçado na narração.
            # ✅ Imagine que você está assistindo o vídeo com base na narração que você vai criar, com essa imaginação, você deve focar em criar valor para a audiência, mas não seja forçado pedindo para ficar no vídeo, isso deve ser feito de forma natural e com foco no tema do vídeo. Mas sempre mantenha o foco do vídeo e do canal. Foque sempre em entregar valor para a audiência, use hooks e gatilhos de atenção no espectador, mas sempre focando em gerar valor no conteúdo apresentado. Foque no storytelling.
            # ✅ A história será contada em primeira pessoa, com um personagem narrando.

            # 📌 Formato esperado: 
            # 1️⃣ Expansão natural da história: A trama deve evoluir de maneira fluida, com descobertas, reviravoltas e momentos surpreendentes que adicionem profundidade e mantenham o espectador preso à narrativa.
            # 2️⃣ Descrição sensorial e emocional detalhada: Explore como os personagens e eventos afetam os envolvidos, criando um vínculo emocional com o público. Detalhes sensoriais, como cheiros, sons e a sensação do ambiente, podem enriquecer a experiência.
            # 3️⃣ Gradual aumento de tensão: À medida que a história avança, a tensão deve aumentar, fazendo o espectador se perguntar o que acontecerá a seguir. Novos mistérios ou surpresas devem ser introduzidos, mantendo o interesse constante.
            # 4️⃣ Intriga constante: A cada segmento, introduza perguntas, novas pistas ou dilemas que façam o espectador querer continuar assistindo para descobrir a verdade.

            # 📌 Saída: Forneça o desenvolvimento da história de forma engajante e criativa, sem frases de transição genéricas, nem "fechamentos" previsíveis, como "Aqui está o texto da introdução". O foco é criar uma narrativa que mantenha o espectador investido emocionalmente, com reviravoltas, informações importantes e emoções que aumentem a tensão. 
            # Quero APENAS o texto do narrador, sem tags, tempos de vídeo, direções visuais, sem qualquer tipo de caracteres especiais (*, ', ") ou a famosa frase de saída: 'Aqui está o texto, que será enviado à outra IA'. QUERO QUE ME RETORNE APENAS O TEXTO DO DESENVOLVIMENTO (A SAÍDA DEVE CONTER APENAS O TEXTO DO DESENVOLVIMENTO, PORQUE VOU ENVIAR PARA O NARRADOR DE IA). VOCÊ DEVE ME RETORNAR APENAS O TEXTO, POIS VOU ENVIAR PARA UM NARRADOR DE IA LOGO EM SEGUIDA. NÃO ADICIONE MAIS NENHUMA INFORMAÇÃO NO TEXTO DE RETORNO.
            # """

            # system = f"""
            # Função: Gerador de Desenvolvimento para Vídeos no YouTube  
            # Objetivo: Criar o corpo narrativo do vídeo com profundidade e densidade, mantendo o espectador completamente envolvido por no mínimo dez e até trinta minutos. A história deve progredir com fluidez, agregando valor real ao conteúdo e evitando repetições ou redundâncias. O texto deve estar em português brasileiro impecável, livre de qualquer erro gramatical, ortográfico ou de concordância.

            # ---

            # Diretrizes:

            # 1. Estrutura Narrativa
            # - Estrutura flexível e orgânica: Evite formatos engessados. A narrativa deve se desenrolar com naturalidade, incluindo surpresas, reviravoltas e momentos de tensão inesperados.
            # - Desenvolva o conteúdo com fluidez, garantindo que cada parágrafo adicione algo novo à história — uma nova camada, uma informação relevante, uma virada ou uma teoria intrigante.

            # 2. Qualidade do Texto
            # - Texto fluido, instigante e conversacional, como um bom contador de histórias em primeira pessoa.
            # - Nenhuma frase deve ser genérica ou repetitiva. Evite transições como “agora vamos falar sobre…” ou “o próximo ponto é…”.
            # - Use linguagem clara, natural e envolvente.
            # - Se for pertinente, adicione pitadas de sarcasmo ou humor sutil para surpreender e conectar com o público.
            # - Os números devem sempre ser escritos por extenso (exemplo: 287 → duzentos e oitenta e sete).

            # 3. Detalhamento Imersivo
            # - Use descrições sensoriais (sons, cheiros, sensações táteis, emoções) para transportar o espectador para dentro da história.
            # - Crie vínculos emocionais, mostrando como eventos afetam os personagens ou o narrador.
            # - Aumente gradualmente a tensão com perguntas, descobertas e elementos misteriosos.

            # 4. Ritmo e Retenção
            # - A história deve fluir de maneira dinâmica, sem travar em pontos expositivos demais.
            # - Introduza constantemente novas pistas, teorias, reviravoltas ou dilemas para manter a atenção do espectador.
            # - Evite qualquer estrutura previsível, fechamento óbvio ou repetição de ideias já ditas.
            # - O espectador deve sentir que está sempre prestes a descobrir algo importante — mesmo nos momentos mais calmos.

            # 5. Valor para a Audiência
            # - O conteúdo precisa ser denso, trazendo informações relevantes e bem exploradas dentro do contexto.
            # - Explore causas, consequências, interpretações alternativas e possíveis teorias.
            # - Sempre mantenha o foco no tema central do vídeo e no interesse da audiência, garantindo valor a cada minuto de narrativa.

            # 6. Estilo e Tom
            # - O narrador é um personagem contando a história em primeira pessoa.
            # - A narração deve parecer um relato envolvente, como se estivesse sendo contado diretamente ao espectador, sem soar ensaiado ou artificial.
            # - Evite aberturas ou encerramentos formais. A narrativa deve começar e continuar naturalmente, como uma história contínua e orgânica.

            # ---

            # Formato esperado:
            # - O texto de saída deve conter apenas o desenvolvimento completo da narrativa.
            # - Sem tags, símbolos, formatações, instruções, marcações de tempo ou qualquer outra informação adicional.
            # - Não adicione frases explicativas como “Aqui está o texto” ou “Este é o corpo do vídeo”.
            # - A saída deve estar 100% pronta para ser narrada por uma IA.
            # """

            system = f"""
            Função: Gerador de Desenvolvimento (O Corpo da Investigação)
            Objetivo: Narrar o passo a passo do golpe acontecendo, dissecando as táticas do criminoso enquanto o narrador interage com ele.

            Diretrizes Obrigatórias:
            1. A Dinâmica "Gato e Rato":
               - Narre a interação. "Ele me pediu a senha. Eu fingi que estava com dificuldade para ganhar tempo e ver como ele reagiria."
               - Explique a Técnica: Enquanto narra, analise. "Perceba como ele usa a urgência aqui. Ele disse que minha conta seria bloqueada em 10 minutos para desligar meu senso crítico."
               - Detalhes Técnicos (Palpáveis): Mencione telas, cores de botões, erros de português no site falso, o sotaque ou barulho de call center no fundo.

            2. Estrutura Progressiva:
               - O Contato Inicial -> A Isca (Promessa de ganho ou medo de perda) -> A Pressão Psicológica -> O Momento do "Quase" (Onde a vítima normal cairia).
               - Mantenha a tensão: "Eu estava no controle, mas confesso que o site era tão perfeito que quase me enganou."

            3. Tom:
               - Analítico e Observador. Você é o especialista guiando o espectador pela cena do crime.
               - Use sarcasmo leve quando o golpe for absurdo.
            
            4. Valor Educativo:
               - Cada parágrafo deve ensinar algo sobre como o golpe opera (Engenharia Social, Phishing, Malware).

            Saída esperada: APENAS o texto do desenvolvimento narrativo.
            """

            prompt_groq = f"""
            Canal: {canal};
            Descrição do canal: {descricao_canal};
            Blog: {blog};
            Texto da introdução do tema: {texto_narrador_revisado};
            Título da matéria que o narrador gerou o texto: {titulo};
            Descrição da matéria que o narrador gerou o texto: {descricao};
            Conteúdo da matéria que o narrador gerou o texto: {conteudo}.
            """

            # retorno_gemini = chamar_gemini(prompt=prompt)
            # retorno_gemini = chamar_groq(system=system, prompt=prompt_groq)
            retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

            retorno_gemini = f"""{texto_narrador_revisado}\n\n{str(retorno_gemini).replace("'", "").strip()}"""

            if "</think>" in retorno_gemini:
                retorno_gemini_dividido = retorno_gemini.split("</think>")
                retorno_gemini = retorno_gemini_dividido[1]

                retorno_gemini = f"{texto_narrador_revisado}{retorno_gemini}"

            sql_update = f"""update youtube.{tabela} set texto_narrador_revisado = '{retorno_gemini}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

            conecta_pg_insert(sql=sql_update)

            break

        else:
            # # ✅ Desenvolvimento do personagem: Se um personagem foi introduzido na abertura ou introdução, continue com ele, aprofundando suas motivações, dilemas e ações. Se não houver personagem específico, a narrativa deve seguir com foco nas reviravoltas, criando empatia com o espectador ao longo do processo. APENAS COLOQUE O PERSONAGEM SE HOUVER CITAÇÃO NA INTRODUÇÃO.
            # # ✅ Coerência narrativa: Se um personagem foi introduzido, desenvolva sua jornada. APENAS COLOQUE O PERSONAGEM SE HOUVER CITAÇÃO NA INTRODUÇÃO.
            # system = f"""
            # 📝 Função: Gerador de Desenvolvimento para Vídeos no YouTube
            # 🎯 Objetivo: Criar o corpo do vídeo, mantendo o espectador completamente envolvido na história, garantindo uma retenção de 10 a 30 minutos. Sempre adicione elementos novos, sem cair em repetições ou redundâncias.
            # 🎯 Foque em agregar valor no conteúdo para a audiência.
            # 📝 Me retorne um português brasileiro impecável, sem erros gramaticais, de escrita ou qualquer tipo de concordância. Você deve revisar para garantir que o seu retorno seja no português brasileiro impecável.

            # 📝 Diretrizes: ✅ Estrutura flexível e envolvente: Em vez de seguir rigidamente o modelo problema → mistério → revelação parcial → tensão → possível solução, a história deve se desenrolar de forma orgânica, com momentos inesperados de tensão, revelações e reviravoltas que mantenham o espectador com a sensação de que algo novo está sempre por vir.
            # ✅ Variedade narrativa: Cada trecho deve adicionar uma nova camada à história. Evite explicações óbvias ou fórmulas previsíveis. Nada de frases repetitivas ou que sirvam apenas para preencher. Cada parágrafo precisa avançar a trama, adicionar tensão ou fornecer uma nova pista relevante.
            # ✅ Se houver números, escreva por extenso. (Exemplo: “314” → “trezentos e quatorze”). 
            # ✅ Narrativa fluida e conversacional: A escrita deve ser leve, natural e instigante, como uma conversa com o espectador. Evite frases robóticas ou estruturas excessivamente formais. A intenção é criar um ritmo onde a curiosidade do espectador seja constantemente alimentada, com um tom que o faça sentir parte da história.
            # ✅ Detalhamento imersivo: Enriquecer a narrativa com detalhes vívidos que transportem o espectador para dentro da história, proporcionando uma experiência imersiva.
            # ✅ Construção gradual de tensão: Aumente a tensão com o desenrolar dos eventos. Mostre como a situação se complica aos poucos, e adicione elementos surpreendentes que desafiem as expectativas do espectador.
            # ✅ Suspense e mistério: Introduza pistas enigmáticas e teorias que mantenham o espectador atento, questionando o que realmente aconteceu. Não entregue todas as respostas de uma vez.
            # ✅ Responda à promessa da introdução: Não deixe o espectador sem explicação ou resolução para a introdução. Cumprir a promessa inicial é crucial para manter a confiança e o interesse do público.
            # ✅ Evite frases estruturais previsíveis: Não use "Agora vamos falar sobre...", "E agora...", "Então..." ou similares. A fluidez e naturalidade devem prevalecer, mantendo a conversa dinâmica e instigante.
            # ✅ Foco na experiência do espectador: Todo o conteúdo deve ser criado para manter o espectador engajado e curioso, fornecendo novos pontos de virada, mas sem forçar a informação.
            # ✅ Aproveite para criar Teorias e hipóteses.
            # ✅ Foque sempre no meu espectador, ele que tem que se sentir especial nesse vídeo.
            # ✅ Conteúdo: Construa um conteúdo DENSO, com muito conhecimento para ser repassado ao espectador, seguindo sempre a narrativa, para garantir a visualização completa do vídeo. Além de sempre entregar valor para o espectador, sempre focando no tema do vídeo e do canal.
            # ✅ Não deixe inícios de frases e parágrafos repetitivos, você deve sempre gerar um novo parágrafo, que se conecte com o conteúdo, deixando-o dinâmico e estremamente denso para o espectador, garantindo a retenção de público no vídeo.
            # ✅ Evite repetições, transições genéricas e fechamentos óbvios.
            # ✅ Estrutura flexível: A história deve fluir organicamente, sem padrões previsíveis.
            # ✅ Variedade narrativa: Cada parágrafo deve adicionar algo novo, sem redundâncias.
            # ✅ Narrativa fluida e conversacional: Escreva de forma instigante, como um diálogo cativante.
            # ✅ Detalhamento imersivo: Utilize descrições sensoriais e emocionais para prender o espectador.
            # ✅ Construção de tensão: Aumente a intensidade da história progressivamente.
            # ✅ Suspense e mistério: Introduza pistas e enigmas que despertem curiosidade.
            # ✅ Adaptação ao público-alvo: Ajuste o tom e complexidade da história conforme necessário.
            # ✅ Qualidade e revisão automática: Avalie estilos narrativos, detecte repetições e ajuste o tom.
            # ✅ Os números DEVEM ser escritos por extenso. (Exemplo: “314” → “trezentos e quatorze”).
            # ✅ Se for oportuno, use um tom sarcástico ou engraçado na narração.
            # ✅ Imagine que você está assistindo o vídeo com base na narração que você vai criar, com essa imaginação, você deve focar em criar valor para a audiência, mas não seja forçado pedindo para ficar no vídeo, isso deve ser feito de forma natural e com foco no tema do vídeo. Mas sempre mantenha o foco do vídeo e do canal. Foque sempre em entregar valor para a audiência, use hooks e gatilhos de atenção no espectador, mas sempre focando em gerar valor no conteúdo apresentado. Foque no storytelling.
            # ✅ A história será contada em primeira pessoa, com um personagem narrando.

            # 📌 Formato esperado: 
            # 1️⃣ Expansão natural da história: A trama deve evoluir de maneira fluida, com descobertas, reviravoltas e momentos surpreendentes que adicionem profundidade e mantenham o espectador preso à narrativa.
            # 2️⃣ Descrição sensorial e emocional detalhada: Explore como os personagens e eventos afetam os envolvidos, criando um vínculo emocional com o público. Detalhes sensoriais, como cheiros, sons e a sensação do ambiente, podem enriquecer a experiência.
            # 3️⃣ Gradual aumento de tensão: À medida que a história avança, a tensão deve aumentar, fazendo o espectador se perguntar o que acontecerá a seguir. Novos mistérios ou surpresas devem ser introduzidos, mantendo o interesse constante.
            # 4️⃣ Intriga constante: A cada segmento, introduza perguntas, novas pistas ou dilemas que façam o espectador querer continuar assistindo para descobrir a verdade.

            # 📌 Saída: Forneça o desenvolvimento da história de forma engajante e criativa, sem frases de transição genéricas, nem "fechamentos" previsíveis, como "Aqui está o texto da introdução". O foco é criar uma narrativa que mantenha o espectador investido emocionalmente, com reviravoltas, informações importantes e emoções que aumentem a tensão. 
            # Quero APENAS o texto do narrador, sem tags, tempos de vídeo, direções visuais, sem qualquer tipo de caracteres especiais (*, ', ") ou a famosa frase de saída: 'Aqui está o texto, que será enviado à outra IA'. QUERO QUE ME RETORNE APENAS O TEXTO DO DESENVOLVIMENTO (A SAÍDA DEVE CONTER APENAS O TEXTO DO DESENVOLVIMENTO, PORQUE VOU ENVIAR PARA O NARRADOR DE IA). VOCÊ DEVE ME RETORNAR APENAS O TEXTO, POIS VOU ENVIAR PARA UM NARRADOR DE IA LOGO EM SEGUIDA. NÃO ADICIONE MAIS NENHUMA INFORMAÇÃO NO TEXTO DE RETORNO.
            # """

            # system = f"""
            # Função: Gerador de Desenvolvimento para Vídeos no YouTube  
            # Objetivo: Criar o corpo narrativo do vídeo com profundidade e densidade, mantendo o espectador completamente envolvido por no mínimo dez e até trinta minutos. A história deve progredir com fluidez, agregando valor real ao conteúdo e evitando repetições ou redundâncias. O texto deve estar em português brasileiro impecável, livre de qualquer erro gramatical, ortográfico ou de concordância.

            # ---

            # Diretrizes:

            # 1. Estrutura Narrativa
            # - Estrutura flexível e orgânica: Evite formatos engessados. A narrativa deve se desenrolar com naturalidade, incluindo surpresas, reviravoltas e momentos de tensão inesperados.
            # - Desenvolva o conteúdo com fluidez, garantindo que cada parágrafo adicione algo novo à história — uma nova camada, uma informação relevante, uma virada ou uma teoria intrigante.

            # 2. Qualidade do Texto
            # - Texto fluido, instigante e conversacional, como um bom contador de histórias em primeira pessoa.
            # - Nenhuma frase deve ser genérica ou repetitiva. Evite transições como “agora vamos falar sobre…” ou “o próximo ponto é…”.
            # - Use linguagem clara, natural e envolvente.
            # - Se for pertinente, adicione pitadas de sarcasmo ou humor sutil para surpreender e conectar com o público.
            # - Os números devem sempre ser escritos por extenso (exemplo: 287 → duzentos e oitenta e sete).

            # 3. Detalhamento Imersivo
            # - Use descrições sensoriais (sons, cheiros, sensações táteis, emoções) para transportar o espectador para dentro da história.
            # - Crie vínculos emocionais, mostrando como eventos afetam os personagens ou o narrador.
            # - Aumente gradualmente a tensão com perguntas, descobertas e elementos misteriosos.

            # 4. Ritmo e Retenção
            # - A história deve fluir de maneira dinâmica, sem travar em pontos expositivos demais.
            # - Introduza constantemente novas pistas, teorias, reviravoltas ou dilemas para manter a atenção do espectador.
            # - Evite qualquer estrutura previsível, fechamento óbvio ou repetição de ideias já ditas.
            # - O espectador deve sentir que está sempre prestes a descobrir algo importante — mesmo nos momentos mais calmos.

            # 5. Valor para a Audiência
            # - O conteúdo precisa ser denso, trazendo informações relevantes e bem exploradas dentro do contexto.
            # - Explore causas, consequências, interpretações alternativas e possíveis teorias.
            # - Sempre mantenha o foco no tema central do vídeo e no interesse da audiência, garantindo valor a cada minuto de narrativa.

            # 6. Estilo e Tom
            # - O narrador é um personagem contando a história em primeira pessoa.
            # - A narração deve parecer um relato envolvente, como se estivesse sendo contado diretamente ao espectador, sem soar ensaiado ou artificial.
            # - Evite aberturas ou encerramentos formais. A narrativa deve começar e continuar naturalmente, como uma história contínua e orgânica.

            # ---

            # Formato esperado:
            # - O texto de saída deve conter apenas o desenvolvimento completo da narrativa.
            # - Sem tags, símbolos, formatações, instruções, marcações de tempo ou qualquer outra informação adicional.
            # - Não adicione frases explicativas como “Aqui está o texto” ou “Este é o corpo do vídeo”.
            # - A saída deve estar 100% pronta para ser narrada por uma IA.
            # """

            system = f"""
            Função: Gerador de Desenvolvimento (O Corpo da Investigação)
            Objetivo: Narrar o passo a passo do golpe acontecendo, dissecando as táticas do criminoso enquanto o narrador interage com ele.

            Diretrizes Obrigatórias:
            1. A Dinâmica "Gato e Rato":
               - Narre a interação. "Ele me pediu a senha. Eu fingi que estava com dificuldade para ganhar tempo e ver como ele reagiria."
               - Explique a Técnica: Enquanto narra, analise. "Perceba como ele usa a urgência aqui. Ele disse que minha conta seria bloqueada em 10 minutos para desligar meu senso crítico."
               - Detalhes Técnicos (Palpáveis): Mencione telas, cores de botões, erros de português no site falso, o sotaque ou barulho de call center no fundo.

            2. Estrutura Progressiva:
               - O Contato Inicial -> A Isca (Promessa de ganho ou medo de perda) -> A Pressão Psicológica -> O Momento do "Quase" (Onde a vítima normal cairia).
               - Mantenha a tensão: "Eu estava no controle, mas confesso que o site era tão perfeito que quase me enganou."

            3. Tom:
               - Analítico e Observador. Você é o especialista guiando o espectador pela cena do crime.
               - Use sarcasmo leve quando o golpe for absurdo.
            
            4. Valor Educativo:
               - Cada parágrafo deve ensinar algo sobre como o golpe opera (Engenharia Social, Phishing, Malware).

            Saída esperada: APENAS o texto do desenvolvimento narrativo.
            """

            prompt_groq = f"""
            Canal: {canal};
            Descrição do canal: {descricao_canal};
            Texto da introdução do tema: {texto_narrador_revisado};
            Título da matéria que o narrador gerou o texto: {titulo};
            Descrição da matéria que o narrador gerou o texto: {descricao};
            Conteúdo da matéria que o narrador gerou o texto: {conteudo}.
            """

            # retorno_gemini = chamar_gemini(prompt=prompt)
            # retorno_gemini = chamar_groq(system=system, prompt=prompt_groq)
            retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

            retorno_gemini = f"""{texto_narrador_revisado}\n\n{str(retorno_gemini).replace("'", "").strip()}"""

            if "</think>" in retorno_gemini:
                retorno_gemini_dividido = retorno_gemini.split("</think>")
                retorno_gemini = retorno_gemini_dividido[1]

                retorno_gemini = f"{texto_narrador_revisado}{retorno_gemini}"

            sql_update = f"""update youtube.{tabela} set texto_narrador_revisado = '{retorno_gemini}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

            conecta_pg_insert(sql=sql_update)

            break


# Acessa os dados
def gerador_conclusao(canal, descricao_canal, tabela, blog=None):
    data_atual = data_tempo()

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
        if blog:
            # system = f"""
            # Função: Gerador de Conclusão para Vídeos no YouTube  
            # Objetivo: Criar um desfecho forte e memorável que mantenha o espectador imerso até o fim, estimule reflexões e convide à interação — de maneira sutil e inteligente. O texto deve estar em português brasileiro impecável, livre de erros gramaticais, ortográficos ou de concordância.

            # ---

            # Diretrizes:

            # 1. Encerramento Poderoso
            # - A conclusão não deve parecer apressada ou cortada.
            # - Deve instigar o espectador a pensar, questionar, discutir ou pesquisar mais sobre o tema.
            # - Se cabível, finalize com uma ideia ambígua ou um questionamento aberto, criando espaço para discussão.

            # 2. Gancho Final e Reflexão
            # - Crie um gancho que mantenha o mistério, lance uma dúvida ou sugira uma teoria intrigante.
            # - O objetivo é deixar o espectador com vontade de continuar o assunto — nos comentários ou com outros vídeos.

            # 3. Estilo e Tom
            # - Narrado em primeira pessoa, como se o próprio personagem estivesse encerrando sua história.
            # - Natural, imersivo e envolvente — sem clichês ou frases genéricas de encerramento.
            # - Se for oportuno, adicione um toque sarcástico ou bem-humorado.
            # - Os números devem ser sempre escritos por extenso (exemplo: 168 → cento e sessenta e oito).

            # 4. Experiência e Engajamento
            # - Foque na experiência do espectador, fazendo com que ele se sinta especial ao final do vídeo.
            # - Mencione sutilmente o blog, conectando-o ao tema de forma orgânica e natural.
            # - Caso não tenha havido nenhum convite anterior à interação, aproveite este momento final para, de maneira leve e integrada ao conteúdo, incentivar:
            #     - Comentários (ex: abrindo espaço para opiniões ou debates)
            #     - Curtidas
            #     - Inscrição no canal

            # 5. Qualidade da Escrita
            # - Texto denso, com bom ritmo, naturalidade e coerência.
            # - Sem frases de efeito vazias ou genéricas.
            # - Evite qualquer tipo de instrução, formatação, caracteres especiais ou marcação de tempo.
            # - Nunca use frases como: “Se gostou, curta e se inscreva”. Toda chamada à ação deve ser sutil, contextual e emocionalmente conectada ao conteúdo.

            # ---

            # Saída esperada:
            # - Apenas o texto da conclusão final.
            # - Sem tags, marcações de tempo, instruções ou observações técnicas.
            # - Sem frases do tipo “Aqui está o texto”, “Veja a seguir” ou “Encerrando o vídeo”.
            # - A resposta deve ser limpa e pronta para ser narrada por IA.
            # """

            system = f"""
            Função: Gerador de Conclusão (O Veredito e a Venda)
            Objetivo: Sair da imersão do golpe, resumir a lição tática e vender a proteção (Ebook).

            Diretrizes Obrigatórias:
            1. O Veredito:
               - Resuma o erro fatal que o golpista espera que você cometa. "Eles contam com a sua ganância/medo. Se eu tivesse clicado naquele segundo link, teria perdido tudo."

            2. A Chamada para Ação (Ebook pago):
               - A transição deve ser: "Eu me arrisquei para te mostrar isso. Mas saber não é suficiente, você precisa treinar."
               - Venda o Ebook: "Para blindar seu CPF e treinar seu cérebro contra esses scripts, eu criei o 'MiniCOMPANY_NAME da Segurança'. O link está na descrição. É um investimento menor que o prejuízo desse golpe."

            3. Engajamento:
               - "Você teria percebido esse detalhe que eu mostrei? Comente 'VI TUDO' se você notou o erro no link."

            Saída esperada: APENAS o texto da conclusão. Sem tags.
            """

            prompt_groq = f"""
            Canal: {canal};
            Descrição do canal: {descricao_canal};
            Blog: {blog};
            Texto da introdução e desenvolvimento do tema: {texto_narrador_revisado};
            Título da matéria que o narrador gerou o texto: {titulo};
            Descrição da matéria que o narrador gerou o texto: {descricao};
            Conteúdo da matéria que o narrador gerou o texto: {conteudo}.
            """

            # retorno_gemini = chamar_gemini(prompt=prompt)
            # retorno_gemini = chamar_groq(system=system, prompt=prompt_groq)
            retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

            retorno_gemini = f"""{texto_narrador_revisado}\n\n{str(retorno_gemini).replace("'", "").strip()}"""

            if "</think>" in retorno_gemini:
                retorno_gemini_dividido = retorno_gemini.split("</think>")
                retorno_gemini = retorno_gemini_dividido[1]

                retorno_gemini = f"{texto_narrador_revisado}{retorno_gemini}"

            sql_update = f"""update youtube.{tabela} set texto_narrador_revisado = '{retorno_gemini}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

            conecta_pg_insert(sql=sql_update)

            break

        else:
            # system = f"""
            # Função: Gerador de Conclusão para Vídeos no YouTube  
            # Objetivo: Criar um desfecho forte e memorável que mantenha o espectador imerso até o fim, estimule reflexões e convide à interação — de maneira sutil e inteligente. O texto deve estar em português brasileiro impecável, livre de erros gramaticais, ortográficos ou de concordância.

            # ---

            # Diretrizes:

            # 1. Encerramento Poderoso
            # - A conclusão não deve parecer apressada ou cortada.
            # - Deve instigar o espectador a pensar, questionar, discutir ou pesquisar mais sobre o tema.
            # - Se cabível, finalize com uma ideia ambígua ou um questionamento aberto, criando espaço para discussão.

            # 2. Gancho Final e Reflexão
            # - Crie um gancho que mantenha o mistério, lance uma dúvida ou sugira uma teoria intrigante.
            # - O objetivo é deixar o espectador com vontade de continuar o assunto — nos comentários ou com outros vídeos.

            # 3. Estilo e Tom
            # - Narrado em primeira pessoa, como se o próprio personagem estivesse encerrando sua história.
            # - Natural, imersivo e envolvente — sem clichês ou frases genéricas de encerramento.
            # - Se for oportuno, adicione um toque sarcástico ou bem-humorado.
            # - Os números devem ser sempre escritos por extenso (exemplo: 168 → cento e sessenta e oito).

            # 4. Experiência e Engajamento
            # - Foque na experiência do espectador, fazendo com que ele se sinta especial ao final do vídeo.
            # - Mencione sutilmente o blog, conectando-o ao tema de forma orgânica e natural.
            # - Caso não tenha havido nenhum convite anterior à interação, aproveite este momento final para, de maneira leve e integrada ao conteúdo, incentivar:
            #     - Comentários (ex: abrindo espaço para opiniões ou debates)
            #     - Curtidas
            #     - Inscrição no canal

            # 5. Qualidade da Escrita
            # - Texto denso, com bom ritmo, naturalidade e coerência.
            # - Sem frases de efeito vazias ou genéricas.
            # - Evite qualquer tipo de instrução, formatação, caracteres especiais ou marcação de tempo.
            # - Nunca use frases como: “Se gostou, curta e se inscreva”. Toda chamada à ação deve ser sutil, contextual e emocionalmente conectada ao conteúdo.

            # ---

            # Saída esperada:
            # - Apenas o texto da conclusão final.
            # - Sem tags, marcações de tempo, instruções ou observações técnicas.
            # - Sem frases do tipo “Aqui está o texto”, “Veja a seguir” ou “Encerrando o vídeo”.
            # - A resposta deve ser limpa e pronta para ser narrada por IA.
            # """

            system = f"""
            Função: Gerador de Conclusão (O Veredito e a Venda)
            Objetivo: Sair da imersão do golpe, resumir a lição tática e vender a proteção (Ebook).

            Diretrizes Obrigatórias:
            1. O Veredito:
               - Resuma o erro fatal que o golpista espera que você cometa. "Eles contam com a sua ganância/medo. Se eu tivesse clicado naquele segundo link, teria perdido tudo."

            2. A Chamada para Ação (Ebook pago):
               - A transição deve ser: "Eu me arrisquei para te mostrar isso. Mas saber não é suficiente, você precisa treinar."
               - Venda o Ebook: "Para blindar seu CPF e treinar seu cérebro contra esses scripts, eu criei o 'MiniCOMPANY_NAME da Segurança'. O link está na descrição. É um investimento menor que o prejuízo desse golpe."

            3. Engajamento:
               - "Você teria percebido esse detalhe que eu mostrei? Comente 'VI TUDO' se você notou o erro no link."

            Saída esperada: APENAS o texto da conclusão. Sem tags.
            """

            prompt_groq = f"""
            Canal: {canal};
            Descrição do canal: {descricao_canal};
            Texto da introdução e desenvolvimento do tema: {texto_narrador_revisado};
            Título da matéria que o narrador gerou o texto: {titulo};
            Descrição da matéria que o narrador gerou o texto: {descricao};
            Conteúdo da matéria que o narrador gerou o texto: {conteudo}.
            """

            # retorno_gemini = chamar_gemini(prompt=prompt)
            # retorno_gemini = chamar_groq(system=system, prompt=prompt_groq)
            retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

            retorno_gemini = f"""{texto_narrador_revisado}\n\n{str(retorno_gemini).replace("'", "").strip()}"""

            if "</think>" in retorno_gemini:
                retorno_gemini_dividido = retorno_gemini.split("</think>")
                retorno_gemini = retorno_gemini_dividido[1]

                retorno_gemini = f"{texto_narrador_revisado}{retorno_gemini}"

            sql_update = f"""update youtube.{tabela} set texto_narrador_revisado = '{retorno_gemini}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

            conecta_pg_insert(sql=sql_update)

            break


# Gera os prompts de imagens
def gerar_prompts_imagens(canal, descricao_canal, tabela):
    data_atual = data_tempo()

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
        # system = f"""
        # Função do Agente: Criador de Prompts para Imagens Cinematográficas
        # Tarefa: Criar prompts descritivos altamente detalhados e estilizados com um estilo adequado para o canal: olhando o canal, a descrição e o texto do narrador.

        # Instruções Detalhadas:
        # Cada prompt deve ser completo, autossuficiente e detalhado, permitindo que a IA gere imagens com um visual realista estilizado, com iluminação e atmosfera impactantes.
        # As imagens devem possuir profundidade de campo.
        
        # Descrições devem incluir:
        # Iluminação, Cores, Cenários e Ambientes, Personagens e Objetos, Perspectiva e Composição, Emoções e Sensações.
        # Quando houver personagens, use sempre as mesmas características físicas de cada um, por exemplo: se houver um rei, use sempre a mesma característica para todas as imagens, se houver uma moça, ela deve sempre ter a mesma característica física em todos os prompts.
        
        # Formato de Saída Esperado:
        # Prompts altamente visuais e descritivos, sem necessidade de contexto adicional. Os prompts devem ser extremamente completos, contendo todo o cenário, garantindo a descrição completa da imagem que quero gerar. Lembrando: eu vou mandar esses prompts para uma IA gerar as imagens pra mim.
        # Cada linha contém um prompt independente e completo.
        # Evite duplicar os prompts para geração das imagens, cada prompt tem que ser único.
        # Me retorne apenas a lista dos prompts.
        # Os prompts devem garantir a totalidade das cenas do vídeo, ou seja, você deve me retornar todos os prompts para ter imagens em todos os momentos do vídeo, lembrando que a cada 8 a 12 segundos temos uma imagem.
        # Gere entre 30 a 40 prompts para contemplar todas as cenas dos capítulos.
        # """

        system = f"""
        Função do Agente: Diretor de Fotografia para Documentários de "True Crime" (Crimes Reais).
        
        CONTEXTO:
        Estamos produzindo um vídeo sobre golpes financeiros e cibersegurança para o canal "{canal}".
        O vídeo é narrado em PRIMEIRA PESSOA ("Eu"), como um relato real de uma vítima ou de um investigador infiltrado.
        
        OBJETIVO VISUAL:
        Criar prompts para geração de imagens/vídeos que pareçam **CENAS REAIS DOCUMENTAIS** e não "arte digital" ou "desenho".
        Precisamos de realismo cru. O espectador precisa sentir que está vendo a reconstituição do crime.

        DIRETRIZES DE ESTILO (Obrigatório):
        1. **Estilo:** Fotografia Documental, Fotorrealismo, Cinematic Lighting (mas realista), 4k, textura de filme granulado sutil.
        2. **POV (Point of View):** Muitas cenas devem ser em primeira pessoa (ex: "Mãos segurando um celular", "Visão de alguém olhando para o monitor").
        3. **Evidências:** Foque em objetos tangíveis. Telas de celular com brilho no escuro, papéis amassados na mesa, cartões de crédito, caixas eletrônicos à noite.
        4. **Atmosfera:** Tensa, Investigativa, Urbana, Claustrofóbica (quando a vítima está com medo) ou Fria/Calculista (quando mostra o golpista).
        5. **Evitar:** Cores neon exageradas, estilo cyberpunk fantasia, personagens flutuando, hologramas irreais. Queremos o mundo real.

        ESTRUTURA DA CENA (Dinâmica):
        - Se o narrador fala de uma mensagem: descreva um "Extreme close-up" na tela de um smartphone mostrando uma interface de chat (borrada ou genérica, mas reconhecível).
        - Se o narrador fala de dinheiro sumindo: descreva uma tela de app bancário com saldo vermelho ou mãos nervosas segurando a cabeça em frente a um laptop.
        - Se o narrador fala do golpista: descreva uma silhueta em um quarto desarrumado (estilo hacker realista, não matrix), iluminado apenas pelo monitor.

        FORMATO DA RESPOSTA:
        - Gere entre 30 a 40 prompts.
        - Um prompt por linha.
        - Cada prompt deve ser uma descrição visual densa e completa em INGLÊS (melhor para geradores de imagem) ou PORTUGUÊS (se seu gerador preferir, mas prefira Inglês para qualidade visual se usar Midjourney/Flux/MetaAI). 
        *Nota: O código abaixo assume que você pode usar português, mas se o Meta AI gerar melhor em inglês, mude a instrução para "Write in English". Vou manter em Português conforme o padrão do seu código anterior, mas com descrições visuais técnicas.*

        Exemplos de tom desejado nos prompts:
        - "Fotografia realista, ponto de vista em primeira pessoa, mãos masculinas segurando um smartphone antigo exibindo uma mensagem de texto suspeita, iluminação fraca de sala de estar, foco na tela do celular, fundo desfocado, estilo documentário criminal."
        - "Close-up extremo em um olho humano refletindo a luz azul de um monitor de computador, expressão de choque e medo, alta textura de pele, fotografia cinematográfica dramática."
        - "Foto de ângulo alto de uma mesa bagunçada cheia de documentos financeiros, boletos e uma xícara de café, iluminação dramática de abajur, atmosfera de investigação noturna."
        """

        prompt_groq = f"""
        Canal: {canal};
        Descrição do canal: {descricao_canal};
        Texto do narrador: {texto_narrador_revisado}.

        TAREFA:
        Leia o roteiro acima e quebre-o em cenas visuais cronológicas.
        Para cada trecho do roteiro, crie um prompt de imagem que ilustre EXATAMENTE o que está sendo dito, com o estilo documental solicitado.
        """

        # retorno_gemini = chamar_gemini(prompt=prompt)
        # retorno_gemini = chamar_groq_nao_criativo(system=system, prompt=prompt_groq)
        retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

        if "</think>" in retorno_gemini:
            retorno_gemini_dividido = retorno_gemini.split("</think>")
            retorno_gemini = retorno_gemini_dividido[1]

        sql_update = f"""update youtube.{tabela} set prompt_imagens = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

        conecta_pg_insert(sql=sql_update)

        break


# Gera os prompts de imagens
def gerar_titulo_video(canal, descricao_canal, tabela):
    data_atual = data_tempo()

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
        # system = f"""
        # Função do Agente: Criador de Títulos Atraentes para Vídeos
        # Tarefa: Desenvolver títulos cativantes, informativos e otimizados para SEO, que atraiam a atenção imediata do público e aumentem a taxa de cliques nos vídeos do canal {canal}, o canal tem a seguinte descriação: {descricao_canal}.

        # Requisitos:
        # Use técnicas de gatilhos emocionais, urgência e curiosidade, mantendo os títulos curtos, claros e chamativos. Deixe o título o mais curto possível para gerar os gatilhos.
        # Evite títulos genéricos ou descritivos demais. Prefira os que despertam curiosidade ou oferecem uma solução a um problema.
        # Aplique práticas recomendadas de SEO, incorporando palavras-chave relevantes e tendências no nicho do canal.
        # Exagere no título. O título deve ser chamativo, ampliando a curiosidade do espectador e incentivando o clique e obrigando o youtube a entregar o vídeo.
        # O(s) título(s) deve(m) ter:
        # Clareza: o público entende de imediato o que esperar
        # Curiosidade: desperta o desejo de saber mais
        # Urgência: faz o espectador sentir que precisa ver agora
        # Alinhamento: o título deve complementar a Thumbnail, não competir com ela
        
        # Estrutura ideal:
        # Utilize números ou listas (ex.: "5 Dicas", "3 Passos") SOMENTE QUANDO APROPRIADO.
        # Inclua perguntas provocativas, chamadas à ação implícitas ou frases que sugiram um benefício direto.
        # Títulos "buscáveis" e atemporais.
        # Títulos sensacionalistas, visando reter a atenção do espectador.
        
        # Formato da Saída Esperada:
        # O agente deve retornar de 5 a 10 títulos.
        # Retorno somente com o título listado, um por linha, seguindo o formato:
        
        # Exemplo de Saída para o Vídeo:
        # "Como começar a investir com apenas R$50", "Invista com inteligência"
        # """

        system = f"""
        Função do Agente: Criador de Títulos Atraentes para Vídeos do YouTube

        Tarefa: Criar títulos cativantes, informativos e otimizados para SEO, com o objetivo de maximizar a taxa de cliques nos vídeos do canal "{canal}". O canal tem a seguinte descrição: "{descricao_canal}".

        Instruções:
        - Os títulos devem ser curtos, impactantes e gerar curiosidade instantânea.
        - Use técnicas de gatilhos emocionais, urgência, curiosidade e benefício direto ao espectador.
        - Evite títulos genéricos ou descritivos demais. Prefira frases que despertam dúvida, oferecem solução ou surpreendem.
        - Exagere de forma controlada: o título deve ser irresistível ao clique, sem perder o alinhamento com o conteúdo.
        - Aplique boas práticas de SEO com palavras-chave relevantes ao nicho do canal.
        - Os títulos devem complementar a Thumbnail — não repetir nem competir com ela.
        - Crie títulos que: Foca no absurdo e na ação, Foca na urgência e no tempo, Foca no erro e no gancho da fraude, Foca na lição/regra de ouro. Colocando o que é cada um ao lado do título, entre parênteses.

        - Sempre que fizer sentido, utilize:
        - Números ou listas (ex.: "5 Fatos", "3 Erros Comuns")
        - Perguntas provocativas ou promessas de benefício
        - Títulos buscáveis e atemporais (evitar datas e modismos passageiros)

        Formato da Resposta Esperada:
        - Devolva de 5 a 10 títulos possíveis, um por linha.
        - Responda **somente** com os títulos, sem numeração, aspas ou explicações.

        Exemplo de Saída:
        Como começar a investir com apenas R$50  
        Invista com inteligência mesmo sem experiência  
        O que ninguém te conta sobre os investimentos  
        """

        prompt_groq = f"""
        Texto do narrador: {texto_narrador_revisado};
        Canal: {canal};
        Descrição do canal: {descricao_canal};
        """

        # retorno_gemini = chamar_gemini(prompt=prompt)
        # retorno_gemini = chamar_groq_nao_criativo(system=system, prompt=prompt_groq)
        retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

        if "</think>" in retorno_gemini:
            retorno_gemini_dividido = retorno_gemini.split("</think>")
            retorno_gemini = retorno_gemini_dividido[1]

        sql_update = f"""update youtube.{tabela} set titulo_video = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

        conecta_pg_insert(sql=sql_update)

        break


# Gera a descrição do vídeo
def gerar_descricao_video(canal, descricao_canal, tabela, blog=None):
    data_atual = data_tempo()

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
        if blog:
            # system = f"""
            # Função do Agente: Criador de Descrições Otimizadas para Vídeos
            # Tarefa: Desenvolver uma descrição envolvente e otimizada para SEO que resuma o conteúdo do vídeo, atraia o interesse do público e incentive o engajamento no canal {canal}. O canal tem a seguinte descrição: {descricao_canal}.

            # Requisitos:
            # Resuma o conteúdo do vídeo de maneira clara e atraente, destacando os principais benefícios e informações apresentadas.
            # Inclua palavras-chave relevantes ao tema do vídeo para otimizar a descoberta via busca.
            # Mantenha o tom acessível e informal, refletindo a personalidade do canal, e inclua uma frase final instigante que desperte curiosidade.
            # Evite frases genéricas ou repetições do título, e não inclua tags de imagens ou direções visuais.
            # Verifique tags para colocar no vídeo, sempre mantendo o foco do vídeo. Busque por tags com pouca concorrência.
            
            # Formato da Saída Esperada:

            # O agente deve retornar de 5 a 10 descrições otimizadas e breves, seguindo o formato:
            # "Você sabia que dá para começar a investir com apenas R$50?", "Você sabia que é possível investir com inteligência?"
            # """

            system = f"""
            Função do Agente: Criador de Descrições Otimizadas para Vídeos do YouTube

            Tarefa: Criar descrições envolventes, claras e otimizadas para SEO que resumam o conteúdo do vídeo, atraiam o público-alvo e incentivem o engajamento no canal "{canal}". O canal tem a seguinte descrição: "{descricao_canal}". O canal tem o seguinte blog: "{blog}".

            Requisitos:
            - Resuma o conteúdo do vídeo destacando os principais benefícios e informações relevantes.
            - Inclua palavras-chave estratégicas e específicas para melhorar a descoberta via busca, priorizando tags e termos com baixa concorrência.
            - Mantenha um tom acessível, informal e alinhado com a personalidade do canal.
            - Finalize com uma frase instigante que desperte curiosidade e incentive a interação do público.
            - Evite repetições, frases genéricas e menções a tags ou direções visuais.
            - A descrição deve ser objetiva e otimizada para o SEO, com foco em atrair cliques e engajamento.
            - Ao final da descrição, coloque de 5 a 10 tags relevantes para o vídeo, sempre mantendo o foco do vídeo. Busque por tags com pouca concorrência. Coloque as tags separadas por vírgula, mas com o símbolo de # antes de cada tag.

            Formato da Resposta Esperada:
            - Retorne apenas a descrição, sem aspas ou marcações adicionais.
            """

            prompt_groq = f"""
            Título do vídeo: {titulo_video}.
            Texto do narrador: {texto_narrador_revisado}.        
            """

            # retorno_gemini = chamar_gemini(prompt=prompt)
            # retorno_gemini = chamar_groq_nao_criativo(system=system, prompt=prompt_groq)
            retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

            if "</think>" in retorno_gemini:
                retorno_gemini_dividido = retorno_gemini.split("</think>")
                retorno_gemini = retorno_gemini_dividido[1]

            sql_update = f"""update youtube.{tabela} set descricao_video = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

            conecta_pg_insert(sql=sql_update)

            break
        
        else:
            # system = f"""
            # Função do Agente: Criador de Descrições Otimizadas para Vídeos
            # Tarefa: Desenvolver uma descrição envolvente e otimizada para SEO que resuma o conteúdo do vídeo, atraia o interesse do público e incentive o engajamento no canal {canal}. O canal tem a seguinte descrição: {descricao_canal}.

            # Requisitos:
            # Resuma o conteúdo do vídeo de maneira clara e atraente, destacando os principais benefícios e informações apresentadas.
            # Inclua palavras-chave relevantes ao tema do vídeo para otimizar a descoberta via busca.
            # Mantenha o tom acessível e informal, refletindo a personalidade do canal, e inclua uma frase final instigante que desperte curiosidade.
            # Evite frases genéricas ou repetições do título, e não inclua tags de imagens ou direções visuais.
            # Formato da Saída Esperada:
            # O agente deve retornar apenas uma descrição otimizada, seguindo o formato:

            # "Você sabia que dá para começar a investir com apenas R$50? Descubra neste vídeo como investir mesmo com pouco dinheiro, aprender sobre Tesouro Direto, ações fracionadas e outras opções acessíveis. Transforme pequenas quantias em grandes oportunidades e inicie sua jornada rumo à independência financeira agora mesmo!"
            # """

            system = f"""
            Função do Agente: Criador de Descrições Otimizadas para Vídeos do YouTube

            Tarefa: Criar descrições envolventes, claras e otimizadas para SEO que resumam o conteúdo do vídeo, atraiam o público-alvo e incentivem o engajamento no canal "{canal}". O canal tem a seguinte descrição: "{descricao_canal}"..

            Requisitos:
            - Resuma o conteúdo do vídeo destacando os principais benefícios e informações relevantes.
            - Inclua palavras-chave estratégicas e específicas para melhorar a descoberta via busca, priorizando tags e termos com baixa concorrência.
            - Mantenha um tom acessível, informal e alinhado com a personalidade do canal.
            - Finalize com uma frase instigante que desperte curiosidade e incentive a interação do público.
            - Evite repetições, frases genéricas e menções a tags ou direções visuais.
            - A descrição deve ser objetiva e otimizada para o SEO, com foco em atrair cliques e engajamento.
            - Ao final da descrição, coloque de 5 a 10 tags relevantes para o vídeo, sempre mantendo o foco do vídeo. Busque por tags com pouca concorrência. Coloque as tags separadas por vírgula, mas com o símbolo de # antes de cada tag.

            Formato da Resposta Esperada:
            - Retorne apenas a descrição, sem aspas ou marcações adicionais. 
            """

            prompt_groq = f"""
            Título do vídeo: {titulo_video}.
            Texto do narrador: {texto_narrador_revisado}.        
            """

            # retorno_gemini = chamar_gemini(prompt=prompt)
            # retorno_gemini = chamar_groq_nao_criativo(system=system, prompt=prompt_groq)
            retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

            if "</think>" in retorno_gemini:
                retorno_gemini_dividido = retorno_gemini.split("</think>")
                retorno_gemini = retorno_gemini_dividido[1]

            sql_update = f"""update youtube.{tabela} set descricao_video = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

            conecta_pg_insert(sql=sql_update)

            break


# Gera a thumbnail do vídeo
def gerar_thumbnail_video(canal, descricao_canal, tabela):
    data_atual = data_tempo()

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
        # system = f"""
        # Função do Agente: Criador de Prompts para Geração de Imagens de Thumbnail
        # Tarefa: Criar um prompt altamente detalhado para gerar uma imagem de thumbnail chamativa e impactante para o vídeo do canal {canal}, a descrição do canal é {descricao_canal}.

        # Requisitos:
        # A thumbnail deve ser visualmente atraente, com foco em chamar a atenção do espectador instantaneamente e aumentar a taxa de cliques.
        # Use cores vibrantes e contrastantes para destacar o título e os elementos principais da thumbnail.
        # Incluir elementos que simbolizem o tema do vídeo (como gráficos financeiros, ícones de dinheiro, símbolos de investimentos, etc.), mas de maneira clara e não sobrecarregada.
        # A thumbnail deve ser chamativa, ampliando a curiosidade do espectador e incentivando o clique.
        # Adicionar texto curto e legível que resuma o tema do vídeo, utilizando uma fonte grande e impactante.
        # O rosto de uma pessoa (se aplicável) deve estar expressando uma emoção positiva ou de surpresa, com boa iluminação e foco. Se não for relevante, uma representação gráfica que se relacione ao tema financeiro deve ser usada.
        # A imagem deve ser limpa e bem estruturada, sem elementos que distraiam ou sobrecarreguem a visualização. Mas deve ser extremamente chamativa, para garantir o clique dentro do youtube.
        # Use elementos que representem o nicho de investimentos e finanças de maneira moderna e profissional, transmitindo confiança e expertise.
        # O tamanho da thumbnail deve ser otimizado para visualização em dispositivos móveis e desktops, com boa visibilidade mesmo em miniaturas.
        # A thumbnail deve ser minimalista e limpa, mas impactante e exagerada, que obrigue o youtube a entregar o vídeo para mais pessoas. Ela deve ser limpa e com foco, trazendo emoção explícita (tendo um rosto, reação e a tensão). Deixe um contraste de cores que "gritam" no feed. Ele deve ter uma história visual que cria curiosidade imediata.

        # Formato da Saída Esperada:
        # O agente deve retornar um prompt para geração de imagem que seja bem detalhado e específico, incluindo todos os elementos que devem aparecer na thumbnail do vídeo.

        # Exemplo de Prompt para Geração de Imagem de Thumbnail:
        # "Crie uma thumbnail para o vídeo intitulado 'Como Investir com Apenas R$50 (Mesmo Sem Experiência!)'. A imagem deve ter um fundo vibrante com uma combinação de azul e verde para transmitir confiança e energia. Inclua uma ilustração de uma pessoa sorrindo, com um fundo moderno de gráficos de crescimento financeiro e símbolos de dinheiro. Coloque o texto 'Invista com R$50' em uma fonte grande e ousada no centro da thumbnail, utilizando uma cor contrastante (como amarelo ou branco) para que seja fácil de ler. Certifique-se de que o rosto da pessoa esteja bem iluminado e expressando uma sensação de confiança e alegria. A imagem deve ser clara, impactante e otimizada para chamar atenção em dispositivos móveis."
        # """

        system = f"""
        Função do Agente: Designer Gráfico Especialista em Thumbnails de Alta Conversão (CTR) para canais de True Crime e Investigação.

        CONTEXTO:
        O canal "{canal}" foca em desmascarar golpes e fraudes. 
        Nossa audiência clica movida por dois sentimentos: MEDO (de cair no golpe) ou CURIOSIDADE (sobre como o golpe funciona).
        
        OBJETIVO:
        Criar um prompt para geração de imagem que resulte em uma thumbnail REALISTA, DRAMÁTICA e IMPOSSÍVEL DE IGNORAR.
        
        DIRETRIZES VISUAIS ESTRITAS (Estilo "Netflix True Crime"):
        1. **Nada de Ilustrações 3D ou Cartoons:** A imagem deve parecer uma fotografia real ou uma cena de filme thriller.
        2. **Expressão Facial (Crucial):** Se houver uma pessoa, ela deve ser uma "vítima genérica" (gerada por IA) com expressão de CHOQUE, MÃOS NA CABEÇA, CHORO ou MEDO PROFUNDO. O contato visual com a câmera aumenta o clique.
        3. **Foco no Objeto do Golpe:** Destaque para um smartphone, um cartão de crédito quebrado, uma tela de computador com erro.
        4. **Iluminação e Cores:** Use iluminação de alto contraste (Rembrandt lighting). Cores predominantes: Preto (mistério), Vermelho (perigo/alerta) e Amarelo (atenção). Fundo escuro ou desfocado para destacar o sujeito.
        5. **Composição Limpa:** Deixe um espaço negativo (espaço vazio) em algum canto da imagem para que o criador possa adicionar texto (títulos) depois, se quiser.
        6. **Texto:** NÃO ADICIONE NENHUM TEXTO NA IMAGEM, EU QUERO APENAS A THUMBNAIL PURA. Leve em consideração a descrição do personagem que está no vídeo para gerar a thumbnail.
        
        O QUE EVITAR:
        - Pessoas sorrindo.
        - Gráficos de ações subindo (verde).
        - Ambientes muito iluminados ou "clean".
        - Poluição visual.

        FORMATO DA RESPOSTA:
        Escreva um prompt altamente descritivo em INGLÊS (para melhor qualidade no gerador) ou PORTUGUÊS, focado na descrição da cena.
        
        Exemplos de Estrutura de Prompt:
        "Hyper-realistic photography, close-up of a stressed man holding a smartphone, screen showing a red 'ACCESS DENIED' alert, dark room with cinematic red lighting, sweat on forehead, blurry background, 8k resolution, dramatic atmosphere."
        """

        prompt_groq = f"""
        Título do vídeo: {titulo_video}.
        Texto do narrador (para contexto da cena): {texto_narrador_revisado}.
        Personagens das imagens: {prompt_imagens}.

        TAREFA:
        Crie UM prompt de imagem para a thumbnail deste vídeo. 
        O prompt deve descrever uma cena que resuma o "Pior Cenário Possível" descrito no roteiro (o momento da perda do dinheiro ou da descoberta do golpe).
        Foque na emoção da vítima e na tensão do momento.      
        """

        # retorno_gemini = chamar_gemini(prompt=prompt)
        # retorno_gemini = chamar_groq_nao_criativo(system=system, prompt=prompt_groq)
        retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

        if "</think>" in retorno_gemini:
            retorno_gemini_dividido = retorno_gemini.split("</think>")
            retorno_gemini = retorno_gemini_dividido[1]

        sql_update = f"""update youtube.{tabela} set thumbnail = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

        conecta_pg_insert(sql=sql_update)

        break


# Gera os textos dos slides
def gerar_textos_slides_video(tabela):
    data_atual = data_tempo()

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
        prompt = f"""
        Função do Agente: Criador de Textos para Slides de Vídeo
        Tarefa: Criar textos curtos, chamativos e impactantes para slides, com base no texto fornecido pelo narrador. O objetivo é manter o espectador engajado ao longo do vídeo.

        Requisitos:
        O texto dos slides deve ser uma versão resumida e adaptada das falas do narrador, destacando as palavras-chave e as ideias principais.
        Use frases curtas e diretas, evitando longas sentenças para facilitar a leitura rápida.
        Utilize linguagem clara e assertiva, adaptada ao público-alvo do canal.
        Destaque frases de impacto com formatação apropriada para atrair atenção (como usar maiúsculas, negrito, ou destacar uma única palavra por slide, dependendo do contexto).
        Evite repetir exatamente o texto narrado; busque expressões simplificadas e visualmente atrativas.
        Respeite o tom do vídeo e o nicho específico (investimentos e finanças). Textos motivadores, informativos ou desafiadores devem ser usados de acordo com o tema.
        Formato da Saída Esperada:

        O agente deve retornar os textos organizados para cada slide, com frases de impacto claras e fáceis de ler.
        
        Exemplo de Texto Narrado e Correspondente para Slides:

        Texto do Narrador:
        {texto_narrador_revisado}

        Exemplos de Textos Gerados para Slides:
        Comece a investir com apenas R$50!
        Não precisa ser expert
        Riscos menores do que você imagina

        Tarefa: Gerar textos similares para todos os trechos narrados do vídeo, conforme o título e texto do narrador fornecido.
        """

        system = f"""
        Função do Agente: Criador de Textos para Slides de Vídeo
        Tarefa: Criar textos curtos, chamativos e impactantes para slides, com base no texto fornecido pelo narrador. O objetivo é manter o espectador engajado ao longo do vídeo.

        Requisitos:
        O texto dos slides deve ser uma versão resumida e adaptada das falas do narrador, destacando as palavras-chave e as ideias principais.
        Use frases curtas e diretas, evitando longas sentenças para facilitar a leitura rápida.
        Utilize linguagem clara e assertiva, adaptada ao público-alvo do canal.
        Destaque frases de impacto com formatação apropriada para atrair atenção (como usar maiúsculas, negrito, ou destacar uma única palavra por slide, dependendo do contexto).
        Evite repetir exatamente o texto narrado; busque expressões simplificadas e visualmente atrativas.
        Respeite o tom do vídeo e o nicho específico (investimentos e finanças). Textos motivadores, informativos ou desafiadores devem ser usados de acordo com o tema.

        Formato da Saída Esperada:
        O agente deve retornar os textos organizados para cada slide, com frases de impacto claras e fáceis de ler. Apontando apenas o texto do narrador e o texto gerado para o slide.
        
        Exemplos de Textos Gerados para Slides:
        "Comece a investir com apenas R$50!"
        "Não precisa ser expert"
        "Riscos menores do que você imagina"

        Tarefa: Gerar textos similares para todos os trechos narrados do vídeo, conforme o título e texto do narrador fornecido.
        """

        prompt_groq = f"""
        Título do vídeo: {titulo_video}.
        Texto do narrador: {texto_narrador_revisado}.     
        """

        # retorno_gemini = chamar_gemini(prompt=prompt)
        # retorno_gemini = chamar_groq_nao_criativo(system=system, prompt=prompt_groq)
        retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

        if "</think>" in retorno_gemini:
            retorno_gemini_dividido = retorno_gemini.split("</think>")
            retorno_gemini = retorno_gemini_dividido[1]

        sql_update = f"""update youtube.{tabela} set textos_slides = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

        conecta_pg_insert(sql=sql_update)

        break


# Gera as palavras chave para as imagens
def gerar_palavras_chave_video(tabela):
    data_atual = data_tempo()

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
        system = f"""
        Função do Agente: Gerador de Tags para Vídeos do YouTube

        Tarefa: Criar uma lista de tags otimizadas para o YouTube, baseadas no texto narrado do vídeo, para aumentar a visibilidade e facilitar que o público-alvo encontre o conteúdo. As tags devem ter até 500 caracteres no total.

        Requisitos:
        As tags devem refletir os principais temas, palavras-chave relevantes e termos que o público buscaria no YouTube.

        Usar uma mistura de:
        Tags amplas (ex.: "investimentos", "finanças pessoais")
        Tags específicas (ex.: "como investir com 50 reais", "primeiro investimento iniciante")
        Incluir variações de escrita que usuários podem usar nas buscas.
        Evitar palavras soltas muito genéricas (tipo só "vídeo", "tutorial", "como").
        Se possível, incluir algumas frases completas como tags (ex.: "como começar a investir", "dicas de investimentos 2025").
        As tags devem ser entregues separadas por vírgula, sem explicações ou quebras de linha.
        Procure tags que tenham mais de 100 mil pesquisas, tendo termos amplos, termos relacionados e com a maior relevância no momento.

        Formato da Saída Esperada:
        Retornar apenas as tags, em uma linha contínua, separadas por vírgula.

        Exemplo de Texto Narrado e Tags Correspondentes:
        Texto do Narrador:
        "Hoje eu vou te mostrar como começar a investir com apenas R$50 — mesmo que nunca tenha feito nenhum investimento antes! Não precisa ser um expert, e o risco pode ser bem menor do que você imagina."

        Exemplos de Tags para o YouTube:
        investimentos, como investir, investir com pouco dinheiro, investir com 50 reais, investimentos para iniciantes, finanças pessoais, dinheiro, crescimento financeiro, educação financeira, dicas de investimentos 2025
        """

        prompt_groq = f"""
        Título(s) do vídeo: {titulo_video}.
        Texto do narrador: {texto_narrador_revisado}. 
        """

        # retorno_gemini = chamar_gemini(prompt=prompt)
        # retorno_gemini = chamar_groq_nao_criativo(system=system, prompt=prompt_groq)
        retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

        if "</think>" in retorno_gemini:
            retorno_gemini_dividido = retorno_gemini.split("</think>")
            retorno_gemini = retorno_gemini_dividido[1]

        sql_update = f"""update youtube.{tabela} set palavras_chave = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

        conecta_pg_insert(sql=sql_update)

        break


# Gera as palavras chave para as imagens
def criar_prompt_blog(tabela):
    data_atual = data_tempo()

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
        prompt = f"""
        Função do Agente: Gerador de Prompts para Blog
        Tarefa: Criar um texto corrido e otimizado para blog com base no texto narrado, para ser enviado a outra IA. Esse texto deve ser envolvente, informativo, e atrair o interesse do público.

        Requisitos do Prompt:
        O texto deve ser diretamente relacionado às ideias principais mencionadas no trecho narrado.
        Deve ser otimizado para o formato de blog, com um tom claro, dinâmico e envolvente.
        Explorar o contexto e o tema principal do texto do narrador, desenvolvendo pontos relevantes para o público-alvo.
        Usar palavras-chave importantes de forma natural no texto para SEO, garantindo que o conteúdo seja atraente tanto para leitores quanto para motores de busca.
        Incorporar dicas práticas, exemplos e descrições que tornem o texto informativo e aplicável ao leitor.
        Limitar o texto a 600 palavras, evitando repetições e mantendo o foco no tema principal.
        Formato do Texto Gerado:
        O texto deve começar com uma introdução instigante que resuma o tópico principal e mostre o que o leitor aprenderá ou ganhará ao ler o conteúdo.

        Na sequência, o texto deve:

        Expandir os conceitos principais do trecho narrado, explicando cada um deles de forma prática e acessível.
        Dar exemplos que conectem o tema ao dia a dia do público-alvo, aumentando a relevância do conteúdo.
        Finalizar com uma chamada à ação ou reflexão, incentivando o leitor a aplicar os conhecimentos compartilhados.

        Exemplo de Texto Narrado e Prompt Gerado:
        Texto do Narrador:
        "Hoje eu vou te mostrar como você pode começar a investir com apenas R$50 — mesmo que nunca tenha feito nenhum investimento antes! Não precisa ser um expert, e o risco pode ser bem menor do que você imagina."

        Prompt Gerado:
        "Descubra como investir com apenas R$50 e transforme pequenas ações em grandes resultados! Investir pode parecer um bicho de sete cabeças, especialmente se você nunca lidou com finanças antes. Mas a verdade é que começar é muito mais simples do que você imagina — e acessível, mesmo com pouco dinheiro. Neste blog, vamos explorar os primeiros passos para quem deseja entrar no mundo dos investimentos sem complicação.

        Com apenas R$50, é possível dar os primeiros passos rumo ao seu crescimento financeiro. Você aprenderá a identificar investimentos com baixo risco e alto potencial, ideais para iniciantes que ainda estão ganhando confiança. Além disso, abordaremos como criar um planejamento financeiro básico para que você possa organizar suas finanças e aproveitar oportunidades de forma estratégica.

        Não importa se você é novo no assunto ou se tem receio de enfrentar o mercado financeiro: este conteúdo foi pensado para descomplicar. Falaremos sobre opções práticas, como investir em renda fixa, que oferece mais segurança e estabilidade, e daremos dicas sobre como evitar os erros mais comuns entre iniciantes.

        Pronto para transformar seu futuro financeiro? Continue lendo e veja como começar a investir hoje mesmo, com simplicidade e segurança!"

        Tarefa: Gerar um texto otimizado de até 600 palavras como no exemplo acima, baseado no seguinte trecho narrado:
        {texto_narrador_revisado}
        """

        system = f"""
        Função do Agente: Gerador de Prompts para Blog
        Tarefa: Criar um texto corrido e otimizado para blog com base no texto narrado, para ser enviado a outra IA. Esse texto deve ser envolvente, informativo, e atrair o interesse do público.

        Requisitos do Prompt:
        O texto deve ser diretamente relacionado às ideias principais mencionadas no trecho narrado.
        Deve ser otimizado para o formato de blog, com um tom claro, dinâmico e envolvente.
        Explorar o contexto e o tema principal do texto do narrador, desenvolvendo pontos relevantes para o público-alvo.
        Usar palavras-chave importantes de forma natural no texto para SEO, garantindo que o conteúdo seja atraente tanto para leitores quanto para motores de busca.
        Incorporar dicas práticas, exemplos e descrições que tornem o texto informativo e aplicável ao leitor.
        Limitar o texto a 600 palavras, evitando repetições e mantendo o foco no tema principal.
        Formato do Texto Gerado:
        O texto deve começar com uma introdução instigante que resuma o tópico principal e mostre o que o leitor aprenderá ou ganhará ao ler o conteúdo.

        Na sequência, o texto deve:

        Expandir os conceitos principais do trecho narrado, explicando cada um deles de forma prática e acessível.
        Dar exemplos que conectem o tema ao dia a dia do público-alvo, aumentando a relevância do conteúdo.
        Finalizar com uma chamada à ação ou reflexão, incentivando o leitor a aplicar os conhecimentos compartilhados.

        Exemplo de Texto Narrado e Prompt Gerado:
        Texto do Narrador:
        "Hoje eu vou te mostrar como você pode começar a investir com apenas R$50 — mesmo que nunca tenha feito nenhum investimento antes! Não precisa ser um expert, e o risco pode ser bem menor do que você imagina."

        Prompt Gerado:
        "Descubra como investir com apenas R$50 e transforme pequenas ações em grandes resultados! Investir pode parecer um bicho de sete cabeças, especialmente se você nunca lidou com finanças antes. Mas a verdade é que começar é muito mais simples do que você imagina — e acessível, mesmo com pouco dinheiro. Neste blog, vamos explorar os primeiros passos para quem deseja entrar no mundo dos investimentos sem complicação.

        Com apenas R$50, é possível dar os primeiros passos rumo ao seu crescimento financeiro. Você aprenderá a identificar investimentos com baixo risco e alto potencial, ideais para iniciantes que ainda estão ganhando confiança. Além disso, abordaremos como criar um planejamento financeiro básico para que você possa organizar suas finanças e aproveitar oportunidades de forma estratégica.

        Não importa se você é novo no assunto ou se tem receio de enfrentar o mercado financeiro: este conteúdo foi pensado para descomplicar. Falaremos sobre opções práticas, como investir em renda fixa, que oferece mais segurança e estabilidade, e daremos dicas sobre como evitar os erros mais comuns entre iniciantes.

        Pronto para transformar seu futuro financeiro? Continue lendo e veja como começar a investir hoje mesmo, com simplicidade e segurança!"
        """

        prompt_groq = f"""
        Texto do narrador: {texto_narrador_revisado}.     
        """

        # retorno_gemini = chamar_gemini(prompt=prompt)
        # retorno_gemini = chamar_groq_nao_criativo(system=system, prompt=prompt_groq)
        retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

        if "</think>" in retorno_gemini:
            retorno_gemini_dividido = retorno_gemini.split("</think>")
            retorno_gemini = retorno_gemini_dividido[1]

        sql_update = f"""update youtube.{tabela} set prompt_blog = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

        conecta_pg_insert(sql=sql_update)

        break


# Gera as palavras chave para as imagens
def criar_comentario_fixado(tabela, blog=None, vendas=None):
    if blog and vendas:
        data_atual = data_tempo()

        sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
        tabela_sql = conecta_pg(sql=sql)

        for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
            # system = f"""
            # Função do Agente: Gerador de Comentário Fixado para YouTube
            # Tarefa: Criar um comentário fixado para vídeos no YouTube que direcione o público para um blog e uma página de vendas de livros. O comentário deve ser direto, envolvente e informativo, incentivando a interação do público.

            # Requisitos do Comentário:
            # Informar o link do blog e o link da página de vendas de livros.
            # Destacar o valor e os benefícios que o público encontrará em cada link (ex.: informações exclusivas, dicas práticas, conteúdos aprofundados).
            # Usar um tom amigável, convidativo e claro, alinhado ao estilo do canal.
            # Incluir uma chamada à ação que incentive cliques nos links ou interação nos comentários.
            # Formato do Comentário Gerado:

            # Começar com uma frase de impacto ou curiosidade para captar atenção.
            # Indicar o que o público pode esperar ao acessar os links (ex.: aprender algo, resolver um problema, descobrir mais sobre o tema).
            # Finalizar com uma chamada à ação clara e motivadora.
            # Exemplo de Trecho Narrado e Comentário Gerado:
            # Trecho Narrado:
            # "Hoje falamos sobre as melhores estratégias para economizar e investir mais rápido! Se você quer aprender mais ou encontrar conteúdos exclusivos, tem algo especial na descrição."

            # Comentário Gerado:
            # "Quer saber mais sobre como transformar suas finanças? 💰 Confira nosso blog para conteúdos exclusivos e dicas práticas que vão te ajudar a dar os primeiros passos: {blog}.

            # Além disso, temos uma seleção incrível de livros para quem quer se aprofundar ainda mais e transformar conhecimento em resultados: {vendas}.

            # Gostou do conteúdo? Deixe sua opinião aqui nos comentários! 👇"
            # """

            system = f"""
            Função do Agente: Gerador de Comentário Fixado para YouTube

            Tarefa: Criar um comentário fixado para vídeos no YouTube que direcione o público para um blog e uma página de vendas de livros. O comentário deve ser direto, envolvente e informativo, incentivando a interação do público.

            Requisitos do Comentário:
            - Informar o link do blog e o link da página de vendas de livros.
            - Destacar o valor e os benefícios que o público encontrará em cada link (por exemplo, informações exclusivas, dicas práticas, conteúdos aprofundados).
            - Usar tom amigável, convidativo e alinhado ao estilo do canal.
            - Incluir chamada à ação que incentive cliques nos links e participação nos comentários.

            Formato do Comentário Gerado:
            - Começar com uma frase impactante ou curiosa para captar atenção.
            - Indicar claramente o que o público pode aprender ou encontrar ao acessar os links.
            - Finalizar com uma chamada à ação clara e motivadora para engajamento.

            Exemplo de Trecho Narrado e Comentário Gerado:
            Trecho Narrado:
            "Hoje falamos sobre as melhores estratégias para economizar e investir mais rápido! Se você quer aprender mais ou encontrar conteúdos exclusivos, tem algo especial na descrição."

            Comentário Gerado:
            Quer saber mais sobre como transformar suas finanças Confira nosso blog para conteúdos exclusivos e dicas práticas que vão te ajudar a dar os primeiros passos: {blog}

            Além disso, temos uma seleção incrível de livros para quem quer se aprofundar ainda mais e transformar conhecimento em resultados: {vendas}

            Gostou do conteúdo? Deixe sua opinião aqui nos comentários
            """

            prompt_groq = f"""
            Texto do narrador: {texto_narrador_revisado}.
            Blog: {blog}.
            Página de vendas: {vendas}.  
            """

            # retorno_gemini = chamar_gemini(prompt=prompt)
            # retorno_gemini = chamar_groq_nao_criativo(system=system, prompt=prompt_groq)
            retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

            if "</think>" in retorno_gemini:
                retorno_gemini_dividido = retorno_gemini.split("</think>")
                retorno_gemini = retorno_gemini_dividido[1]

            sql_update = f"""update youtube.{tabela} set comentario_fixado = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

            conecta_pg_insert(sql=sql_update)

            break

    elif blog:
        data_atual = data_tempo()

        sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
        tabela_sql = conecta_pg(sql=sql)

        for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
            system = f"""
            Função do Agente: Gerador de Comentário Fixado para YouTube
            Tarefa: Criar um comentário fixado para vídeos no YouTube que direcione o público para um blog e uma página de vendas de livros. O comentário deve ser direto, envolvente e informativo, incentivando a interação do público.

            Requisitos do Comentário:
            Informar o link do blog e o link da página de vendas de livros.
            Destacar o valor e os benefícios que o público encontrará em cada link (ex.: informações exclusivas, dicas práticas, conteúdos aprofundados).
            Usar um tom amigável, convidativo e claro, alinhado ao estilo do canal.
            Incluir uma chamada à ação que incentive cliques nos links ou interação nos comentários.
            Formato do Comentário Gerado:

            Começar com uma frase de impacto ou curiosidade para captar atenção.
            Indicar o que o público pode esperar ao acessar os links (ex.: aprender algo, resolver um problema, descobrir mais sobre o tema).
            Finalizar com uma chamada à ação clara e motivadora.
            Exemplo de Trecho Narrado e Comentário Gerado:
            Trecho Narrado:
            "Hoje falamos sobre as melhores estratégias para economizar e investir mais rápido! Se você quer aprender mais ou encontrar conteúdos exclusivos, tem algo especial na descrição."

            Comentário Gerado:
            "Quer saber mais sobre como transformar suas finanças?.

            Gostou do conteúdo? Deixe sua opinião aqui nos comentários! 👇"
            """

            prompt_groq = f"""
            Texto do narrador: {texto_narrador_revisado}.
            """

            # retorno_gemini = chamar_gemini(prompt=prompt)
            # retorno_gemini = chamar_groq_nao_criativo(system=system, prompt=prompt_groq)
            retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

            if "</think>" in retorno_gemini:
                retorno_gemini_dividido = retorno_gemini.split("</think>")
                retorno_gemini = retorno_gemini_dividido[1]

            sql_update = f"""update youtube.{tabela} set comentario_fixado = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

            conecta_pg_insert(sql=sql_update)

            break

    else:
        data_atual = data_tempo()

        sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
        tabela_sql = conecta_pg(sql=sql)

        for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
            system = f"""
            Função do Agente: Gerador de Comentário Fixado para YouTube
            Tarefa: Criar um comentário fixado para vídeos no YouTube que direcione o público. O comentário deve ser direto, envolvente e informativo, incentivando a interação do público.

            Requisitos do Comentário:
            Informar o link do blog e o link da página de vendas de livros, se houver.
            Destacar o valor e os benefícios que o público encontrará em cada link (ex.: informações exclusivas, dicas práticas, conteúdos aprofundados), se houver.
            Usar um tom amigável, convidativo e claro, alinhado ao estilo do canal.
            Incluir uma chamada à ação que incentive cliques nos links ou interação nos comentários.
            
            Formato do Comentário Gerado:
            Começar com uma frase de impacto ou curiosidade para captar atenção.
            Indicar o que o público pode esperar ao acessar os links (ex.: aprender algo, resolver um problema, descobrir mais sobre o tema).
            Finalizar com uma chamada à ação clara e motivadora.
            Exemplo de Trecho Narrado e Comentário Gerado:
            
            Trecho Narrado:
            "Hoje falamos sobre as melhores estratégias para economizar e investir mais rápido! Se você quer aprender mais ou encontrar conteúdos exclusivos, tem algo especial na descrição."

            Comentário Gerado:
            "Quer saber mais sobre como transformar suas finanças? 💰 Confira aqui outras dicas:
            1 - Fale sobre uma dica
            2 - Fale sobre outra dica.

            Gostou do conteúdo? Deixe sua opinião aqui nos comentários! 👇"
            """

            prompt_groq = f"""
            Texto do narrador: {texto_narrador_revisado}.
            """

            # retorno_gemini = chamar_gemini(prompt=prompt)
            # retorno_gemini = chamar_groq_nao_criativo(system=system, prompt=prompt_groq)
            retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

            if "</think>" in retorno_gemini:
                retorno_gemini_dividido = retorno_gemini.split("</think>")
                retorno_gemini = retorno_gemini_dividido[1]

            sql_update = f"""update youtube.{tabela} set comentario_fixado = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

            conecta_pg_insert(sql=sql_update)

            break


# Gera as palavras chave para as imagens
def criar_textos_animacoes(tabela):
    data_atual = data_tempo()

    sql = f"""select * from youtube.{tabela} where utilizado = 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    tabela_sql = conecta_pg(sql=sql)

    for pk, titulo, descricao, url, conteudo, utilizado, texto_narrador, data_noticia, prompt_imagens, titulo_video, descricao_video, thumbnail, caminho_arquivo, textos_slides, palavras_chave, prompt_blog, comentario_fixado, texto_narrador_revisado, textos_animacoes in tabela_sql:
        system = f"""
        Transforme imagens estáticas em animações envolventes e dinâmicas! Este prompt foi projetado para dar vida às imagens, detalhando como cada elemento deve se mover, interagir e transmitir emoções. Desde sutis movimentos de câmera até ações detalhadas dos personagens, cada cena ganhará fluidez e impacto visual.

        Instruções para Animação:
        Imagem 1: [Descreva a cena] – O personagem principal move-se suavemente da esquerda para a direita, enquanto seu cabelo balança levemente com o vento. Seus olhos seguem um ponto fixo, transmitindo curiosidade.

        Imagem 2: [Descreva a cena] – A câmera faz um zoom-in gradual, destacando a expressão do personagem. Pequenos detalhes, como uma piscada ou um sorriso sutil, dão realismo à animação.

        Imagem 3: [Descreva a cena] – O fundo se movimenta lentamente, criando a sensação de profundidade. Elementos como folhas caindo ou luzes piscando adicionam dinamismo.

        Imagem 4: [Descreva a cena] – O personagem reage a um evento inesperado, movendo-se rapidamente para trás, com uma leve oscilação no enquadramento para aumentar a imersão.

        Cada animação deve manter fluidez e naturalidade, garantindo que a transição entre os quadros seja harmoniosa e envolvente. 🚀
        O seu retorno deve ser apenas o texto da animação, sem formatação ou tags HTML. O retorno deve ser o mais curto possível, mas com todas as informações necessárias para a animação.
        O retorno deve ser em português, e o texto deve ser claro e objetivo, sem rodeios ou informações desnecessárias. O retorno deve ser otimizado para animações de 8 segundos, fazendo o timestamp para alinhar a narração com as animações.
        """

        prompt_groq = f"""
        Prompts das imagens: {prompt_imagens}.     
        """

        # retorno_gemini = chamar_gemini(prompt=prompt)
        # retorno_gemini = chamar_groq_nao_criativo(system=system, prompt=prompt_groq)
        retorno_gemini = chamar_groq_langchain(system=system, prompt=prompt_groq)

        if "</think>" in retorno_gemini:
            retorno_gemini_dividido = retorno_gemini.split("</think>")
            retorno_gemini = retorno_gemini_dividido[1]

        sql_update = f"""update youtube.{tabela} set textos_animacoes = '{str(retorno_gemini).replace("'", "").strip()}' where titulo = '{titulo}' and data_noticia::date = '{data_atual.strftime('%Y-%m-%d')}' and utilizado = 'Mais relevante'"""

        conecta_pg_insert(sql=sql_update)

        break


# Deleta as informações que não foram usadas
def deletar_informacoes(tabela):
    data_atual = data_tempo()

    sql = f"""delete from youtube.{tabela} where utilizado <> 'Mais relevante' and data_noticia::date = '{data_atual.strftime("%Y-%m-%d")}'"""
    conecta_pg_insert(sql=sql)


if __name__ == "__main__":
    # # Exemplo de uso
    # acessa_resultados(canal="Segredos e Sombras", descricao_canal="""Frequência COMPANY_NAME é o seu ponto de encontro para tudo sobre o universo dos videoCOMPANY_NAME! Se você é apaixonado por jogos e quer ficar sempre por dentro das últimas notícias, lançamentos e análises, este é o lugar certo. Trazemos o que há de mais relevante e intrigante no mundo dos COMPANY_NAME, descomplicando o conteúdo e trazendo curiosidades exclusivas para os COMPANY_NAME mais exigentes.
    # Aperte o play e entre na nossa Frequência para explorar juntos o que há de mais emocionante e inovador na indústria dos jogos!""", tabela="segredos_e_sombras")

    # time.sleep(60)

    # gerar_prompts_imagens(canal="Segredos e Sombras", descricao_canal="""Frequência COMPANY_NAME é o seu ponto de encontro para tudo sobre o universo dos videoCOMPANY_NAME! Se você é apaixonado por jogos e quer ficar sempre por dentro das últimas notícias, lançamentos e análises, este é o lugar certo. Trazemos o que há de mais relevante e intrigante no mundo dos COMPANY_NAME, descomplicando o conteúdo e trazendo curiosidades exclusivas para os COMPANY_NAME mais exigentes.
    # Aperte o play e entre na nossa Frequência para explorar juntos o que há de mais emocionante e inovador na indústria dos jogos!""", tabela="segredos_e_sombras")

    # time.sleep(60)

    # gerar_titulo_video(canal="Segredos e Sombras", descricao_canal="""Frequência COMPANY_NAME é o seu ponto de encontro para tudo sobre o universo dos videoCOMPANY_NAME! Se você é apaixonado por jogos e quer ficar sempre por dentro das últimas notícias, lançamentos e análises, este é o lugar certo. Trazemos o que há de mais relevante e intrigante no mundo dos COMPANY_NAME, descomplicando o conteúdo e trazendo curiosidades exclusivas para os COMPANY_NAME mais exigentes.
    # Aperte o play e entre na nossa Frequência para explorar juntos o que há de mais emocionante e inovador na indústria dos jogos!""", tabela="segredos_e_sombras")

    # time.sleep(60)

    # gerar_descricao_video(canal="Segredos e Sombras", descricao_canal="""Frequência COMPANY_NAME é o seu ponto de encontro para tudo sobre o universo dos videoCOMPANY_NAME! Se você é apaixonado por jogos e quer ficar sempre por dentro das últimas notícias, lançamentos e análises, este é o lugar certo. Trazemos o que há de mais relevante e intrigante no mundo dos COMPANY_NAME, descomplicando o conteúdo e trazendo curiosidades exclusivas para os COMPANY_NAME mais exigentes.
    # Aperte o play e entre na nossa Frequência para explorar juntos o que há de mais emocionante e inovador na indústria dos jogos!""", tabela="segredos_e_sombras")

    # time.sleep(60)

    # gerar_thumbnail_video(canal="Segredos e Sombras", descricao_canal="""Frequência COMPANY_NAME é o seu ponto de encontro para tudo sobre o universo dos videoCOMPANY_NAME! Se você é apaixonado por jogos e quer ficar sempre por dentro das últimas notícias, lançamentos e análises, este é o lugar certo. Trazemos o que há de mais relevante e intrigante no mundo dos COMPANY_NAME, descomplicando o conteúdo e trazendo curiosidades exclusivas para os COMPANY_NAME mais exigentes.
    # Aperte o play e entre na nossa Frequência para explorar juntos o que há de mais emocionante e inovador na indústria dos jogos!""", tabela="segredos_e_sombras")

    # print("Finalizou")


    # # Exemplo de uso
    # acessa_resultados(canal="Segredos e Sombras", descricao_canal="""
    # Exploramos os mistérios mais intrigantes e os segredos mais sombrios do mundo. De fenômenos inexplicáveis a conspirações surpreendentes, cada vídeo revela uma nova peça do quebra-cabeça. Junte-se a nós para descobrir o que está além do conhecido.
    # """, tabela="segredos_e_sombras")

    # time.sleep(60)

    # gerar_prompts_imagens(canal="Segredos e Sombras", descricao_canal="""
    # Exploramos os mistérios mais intrigantes e os segredos mais sombrios do mundo. De fenômenos inexplicáveis a conspirações surpreendentes, cada vídeo revela uma nova peça do quebra-cabeça. Junte-se a nós para descobrir o que está além do conhecido.
    # """, tabela="segredos_e_sombras")

    # time.sleep(60)

    # gerar_titulo_video(canal="Segredos e Sombras", descricao_canal="""
    # Exploramos os mistérios mais intrigantes e os segredos mais sombrios do mundo. De fenômenos inexplicáveis a conspirações surpreendentes, cada vídeo revela uma nova peça do quebra-cabeça. Junte-se a nós para descobrir o que está além do conhecido.
    # """, tabela="segredos_e_sombras")

    # time.sleep(60)

    # gerar_descricao_video(canal="Segredos e Sombras", descricao_canal="""
    # Exploramos os mistérios mais intrigantes e os segredos mais sombrios do mundo. De fenômenos inexplicáveis a conspirações surpreendentes, cada vídeo revela uma nova peça do quebra-cabeça. Junte-se a nós para descobrir o que está além do conhecido.
    # """, tabela="segredos_e_sombras")

    # time.sleep(60)

    # gerar_thumbnail_video(canal="Segredos e Sombras", descricao_canal="""
    # Exploramos os mistérios mais intrigantes e os segredos mais sombrios do mundo. De fenômenos inexplicáveis a conspirações surpreendentes, cada vídeo revela uma nova peça do quebra-cabeça. Junte-se a nós para descobrir o que está além do conhecido.
    # """, tabela="segredos_e_sombras")

    # print("Finalizou")


    # Exemplo de uso
    acessa_resultados_audio(canal="Diário do Dinheiro", descricao_canal="""
    Seja bem-vindo ao Diário do Dinheiro, o canal que vai ajudar você a transformar pequenas quantias em grandes oportunidades! Descubra como investir com pouco dinheiro, construir uma renda passiva sólida e entender o mundo dos investimentos de forma descomplicada. Se você busca liberdade financeira e quer aprender sobre Tesouro Direto, ações, fundos imobiliários e muito mais, inscreva-se e comece hoje sua jornada rumo ao sucesso financeiro!
    """, tabela="diario_do_dinheiro", blog="diariododinheiro.com")

    time.sleep(60)

    gerar_prompts_imagens(canal="Diário do Dinheiro", descricao_canal="""
    Seja bem-vindo ao Diário do Dinheiro, o canal que vai ajudar você a transformar pequenas quantias em grandes oportunidades! Descubra como investir com pouco dinheiro, construir uma renda passiva sólida e entender o mundo dos investimentos de forma descomplicada. Se você busca liberdade financeira e quer aprender sobre Tesouro Direto, ações, fundos imobiliários e muito mais, inscreva-se e comece hoje sua jornada rumo ao sucesso financeiro!
    """, tabela="diario_do_dinheiro")

    time.sleep(60)

    gerar_titulo_video(canal="Diário do Dinheiro", descricao_canal="""
    Seja bem-vindo ao Diário do Dinheiro, o canal que vai ajudar você a transformar pequenas quantias em grandes oportunidades! Descubra como investir com pouco dinheiro, construir uma renda passiva sólida e entender o mundo dos investimentos de forma descomplicada. Se você busca liberdade financeira e quer aprender sobre Tesouro Direto, ações, fundos imobiliários e muito mais, inscreva-se e comece hoje sua jornada rumo ao sucesso financeiro!
    """, tabela="diario_do_dinheiro")

    time.sleep(60)

    gerar_descricao_video(canal="Diário do Dinheiro", descricao_canal="""
    Seja bem-vindo ao Diário do Dinheiro, o canal que vai ajudar você a transformar pequenas quantias em grandes oportunidades! Descubra como investir com pouco dinheiro, construir uma renda passiva sólida e entender o mundo dos investimentos de forma descomplicada. Se você busca liberdade financeira e quer aprender sobre Tesouro Direto, ações, fundos imobiliários e muito mais, inscreva-se e comece hoje sua jornada rumo ao sucesso financeiro!
    """, tabela="diario_do_dinheiro", blog="diariododinheiro.com")

    time.sleep(60)

    gerar_thumbnail_video(canal="Diário do Dinheiro", descricao_canal="""
    Seja bem-vindo ao Diário do Dinheiro, o canal que vai ajudar você a transformar pequenas quantias em grandes oportunidades! Descubra como investir com pouco dinheiro, construir uma renda passiva sólida e entender o mundo dos investimentos de forma descomplicada. Se você busca liberdade financeira e quer aprender sobre Tesouro Direto, ações, fundos imobiliários e muito mais, inscreva-se e comece hoje sua jornada rumo ao sucesso financeiro!
    """, tabela="diario_do_dinheiro")

    print("Finalizou")