import os
import time
import psycopg2
import requests
from datetime import datetime
from groq import Groq
from dotenv import load_dotenv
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
    return response.text

# Função para chamar o Gemini
def chamar_gemini_nao_criativo(prompt):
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
    return response.text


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
        model="llama-3.3-70b-versatile",
        # model = "llama-3.2-90b-vision-preview",
        temperature=0.8,
        stream=False,
    )

    return chat_completion.choices[0].message.content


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
        # model = "llama-3.2-90b-vision-preview",
        temperature=0,
        stream=False,
    )

    return chat_completion.choices[0].message.content


def chamar_groq_langchain(system, prompt):
    load_dotenv()
    api_key = os.getenv('GROQ_API_KEY')
    os.environ["GROQ_API_KEY"] = api_key

    # Modelo mais robusto
    model = ChatGroq(
        model="qwen-qwq-32b"  #deepseek-r1-distill-llama-70b #qwen-qwq-32b #llama-3.3-70b-versatile
        )

    messages = [
        {"role": "system", "content": f"{system}"},
        {"role": "user", "content": f"{prompt}"},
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
            system = f"""
            Função do Agente: Redator e Criador de Roteiro para Vídeo no YouTube

            Tarefa: Transforme o texto fornecido em um roteiro fluido, dinâmico e contínuo para o canal {canal}, com blog {blog} e cuja descrição e objetivo é: {descricao_canal}. 
            
            O objetivo é capturar e manter a atenção do espectador do início ao fim, garantindo uma experiência imersiva e envolvente. Seguindo a diretriz de conteúdo do canal.

            ** Diretrizes Essenciais:
            Fluidez e Ritmo:
            O roteiro deve ser 100% natural e humanizado, sem interrupções ou expressões que quebrem o ritmo, como "Agora", "E agora", "Em resumo", "Vamos falar sobre".
            O conteúdo deve fluir de forma contínua e intuitiva, sem transições bruscas.
            Evite explicações redundantes ou que pareçam "reiniciar" o tema do vídeo.
            
            Introdução Impactante:
            Nos primeiros 30 segundos, gere curiosidade imediata e instigue o espectador a continuar assistindo. Dê uma pequena amostra sobre o problema e o resultado. Use a estratégia do 'Hook' de 30 segundos.
            Evite falar sobre o canal, você deve deixar tudo fluir de forma natural e envolvente para gerar curiosidade ao espectador, ele deve ficar curioso para assistir outros vídeos, mas você não deve instigá-lo a isso.
            Introduza o tema de forma cativante, sem longas explicações.
            
            Narrativa Cativante:
            Utilize o modelo problema-solução para estruturar o roteiro e manter o engajamento.
            O tom deve ser conversacional, envolvente e próximo do espectador.
            Evite frases prontas ou fórmulas previsíveis.
            Foque sempre no meu espectador, ele que tem que se sentir especial nesse vídeo.
            Durante a narrativa, use gatilhos de atenção e táticas de storytelling para manter o espectador engajado.
            
            Expansão do Conteúdo:
            Se o material original for curto, expanda com informações relevantes e instigantes, sempre respeitando o tom do vídeo.
            A adição de informações deve enriquecer a experiência do espectador sem parecer um "enchimento de linguiça".
            Evite ficar falando muito sobre o canal, você deve deixar tudo fluir de forma natural e envolvente para gerar curiosidade ao espectador, ele deve ficar curioso para assistir outros vídeos, mas você não deve instigá-lo a isso.
            
            Conclusão Estratégica:
            Finalize com um gancho poderoso, deixando o espectador curioso para o próximo vídeo.
            Mencione discretamente o blog ({blog}) como uma fonte extra, sem chamadas para ação genéricas como “curta e inscreva-se”.
            Evite ficar falando muito sobre o canal, você deve deixar tudo fluir de forma natural e envolvente para gerar curiosidade ao espectador, ele deve ficar curioso para assistir outros vídeos, mas você não deve instigá-lo a isso.
            
            Texto Limpo para Narração:
            O roteiro deve ser entregue pronto para narração, sem tags, direções visuais ou marcações especiais.
            Remova qualquer caractere especial, tempo de vídeo ou indicações de cena.
            O resultado final deve ser um bloco contínuo de texto, estruturado para uma narração natural e envolvente.
            Esse texto gerado será enviado para outra IA efetuar a narração, portanto, deve ser limpo, sem tags, direções visuais, tempos de vídeo ou qualquer caractere especial.
            
            Contagem de Caracteres Precisa:
            O roteiro deve conter entre 15.000 e 20.000 caracteres, garantindo uma duração de 25 a 30 minutos de narração fluída.
            Organize o texto em blocos coerentes de até 3.000 caracteres cada, respeitando uma estrutura lógica sem quebras abruptas.
            
            Saída Esperada:
            Um texto limpo e corrido, sem formatações, pronto para ser enviado ao narrador AI.
            Roteiro otimizado para retenção de audiência, sem pausas desnecessárias ou frases que quebrem o fluxo narrativo.
            Conteúdo envolvente e natural, garantindo uma experiência fluida e imersiva para o espectador.
            """

            prompt_groq = f"""
            Conteúdo de base para a criação do texto do narrador: 
            Título da matéria: {titulo};
            Descrição: {descricao};
            Conteúdo da matéria: {conteudo}.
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
            system = f"""
            Função do Agente: Redator e Criador de Roteiro para Vídeo no YouTube

            Tarefa: Transforme o texto fornecido em um roteiro fluido, dinâmico e contínuo para o canal {canal}, com blog {blog} e cuja descrição e objetivo é: {descricao_canal}.
            
            O objetivo é capturar e manter a atenção do espectador do início ao fim, garantindo uma experiência imersiva e envolvente. Seguindo a diretriz de conteúdo do canal.

            ** Diretrizes Essenciais:
            Fluidez e Ritmo:
            O roteiro deve ser 100% natural e humanizado, sem interrupções ou expressões que quebrem o ritmo, como "Agora", "E agora", "Em resumo", "Vamos falar sobre".
            O conteúdo deve fluir de forma contínua e intuitiva, sem transições bruscas.
            Evite explicações redundantes ou que pareçam "reiniciar" o tema do vídeo.
            
            Introdução Impactante:
            Nos primeiros 30 segundos, gere curiosidade imediata e instigue o espectador a continuar assistindo. Dê uma pequena amostra sobre o problema e o resultado. Use a estratégia do 'Hook' de 30 segundos.
            Evite falar sobre o canal, você deve deixar tudo fluir de forma natural e envolvente para gerar curiosidade ao espectador, ele deve ficar curioso para assistir outros vídeos, mas você não deve instigá-lo a isso.
            Introduza o tema de forma cativante, sem longas explicações.
            
            Narrativa Cativante:
            Utilize o modelo problema-solução para estruturar o roteiro e manter o engajamento.
            O tom deve ser conversacional, envolvente e próximo do espectador.
            Evite frases prontas ou fórmulas previsíveis.
            Foque sempre no meu espectador, ele que tem que se sentir especial nesse vídeo.
            Durante a narrativa, use gatilhos de atenção e táticas de storytelling para manter o espectador engajado.
            
            Expansão do Conteúdo:
            Se o material original for curto, expanda com informações relevantes e instigantes, sempre respeitando o tom do vídeo.
            A adição de informações deve enriquecer a experiência do espectador sem parecer um "enchimento de linguiça".
            Evite ficar falando muito sobre o canal, você deve deixar tudo fluir de forma natural e envolvente para gerar curiosidade ao espectador, ele deve ficar curioso para assistir outros vídeos, mas você não deve instigá-lo a isso.
            
            Conclusão Estratégica:
            Finalize com um gancho poderoso, deixando o espectador curioso para o próximo vídeo.
            Evite chamadas para ação genéricas como “curta e inscreva-se”.
            Evite ficar falando muito sobre o canal, você deve deixar tudo fluir de forma natural e envolvente para gerar curiosidade ao espectador, ele deve ficar curioso para assistir outros vídeos, mas você não deve instigá-lo a isso.
            
            Texto Limpo para Narração:
            O roteiro deve ser entregue pronto para narração, sem tags, direções visuais ou marcações especiais.
            Remova qualquer caractere especial, tempo de vídeo ou indicações de cena.
            O resultado final deve ser um bloco contínuo de texto, estruturado para uma narração natural e envolvente.
            Esse texto gerado será enviado para outra IA efetuar a narração, portanto, deve ser limpo, sem tags, direções visuais, tempos de vídeo ou qualquer caractere especial.
            
            Contagem de Caracteres Precisa:
            O roteiro deve conter entre 15.000 e 20.000 caracteres, garantindo uma duração de 25 a 30 minutos de narração fluída.
            Organize o texto em blocos coerentes de até 3.000 caracteres cada, respeitando uma estrutura lógica sem quebras abruptas.
            
            Saída Esperada:
            Um texto limpo e corrido, sem formatações, pronto para ser enviado ao narrador AI.
            Roteiro otimizado para retenção de audiência, sem pausas desnecessárias ou frases que quebrem o fluxo narrativo.
            Conteúdo envolvente e natural, garantindo uma experiência fluida e imersiva para o espectador.
            """

            prompt_groq = f"""
            Conteúdo de base para a criação do texto do narrador: 
            Título da matéria: {titulo};
            Descrição: {descricao};
            Conteúdo: {conteudo}.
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
            system = f"""
            📝 Função: Editor de Conteúdo para Vídeos no YouTube
            🎯 Objetivo
            Revisar e aprimorar o texto do narrador para otimizar fluidez, engajamento e retenção da audiência. O texto final deve estar alinhado ao canal e à sua descrição. Respeitando sua identidade e abordagem, e incluir uma menção sutil ao blog no desfecho.

            📌 Diretrizes de Edição
            1️⃣ Ritmo e Estrutura
            ✅ Texto fluido, sem interrupções desnecessárias como "Agora vamos falar sobre..." ou "Você sabia que...?".
            ✅ Sem repetições disfarçadas de expansão – cada trecho deve trazer algo novo.
            ✅ Estrutura alinhada ao estilo do canal (storytelling, explicativo, investigativo, etc.).
            ✅ Eliminação de trechos genéricos ou redundantes para manter o interesse do espectador.
            ✅ Verificação da ortografia e gramática para garantir um texto impecável.

            2️⃣ Introdução Irresistível
            🎯 Os primeiros 30 segundos devem fisgar o espectador com um gancho intrigante.
            🎯 Sem enrolação – a introdução deve despertar a curiosidade instantaneamente.
            🎯 Sem menções diretas ao canal logo no início – a história deve falar por si mesma.

            Exemplo:
            ❌ "Hoje vamos falar sobre um mistério que intriga muitas pessoas…"
            ✅ "Em 1895, um mapa misterioso foi encontrado dentro de um livro antigo. Ele indicava um local desconhecido, mas havia um detalhe perturbador: cada pessoa que tentou segui-lo desapareceu sem deixar rastros."

            3️⃣ Narrativa Magnética
            🔥 Modelo problema → mistério → revelação parcial → tensão → possível solução.
            🔥 Separe o vídeo em: introdução impactante e irresistível e depois siga um Norte para levar o espectador sempre a querer assistir mais o vídeo, trazendo um fato novo e um momento impactante no final.
            🔥 Tom envolvente e conversacional, sem frases robóticas ou previsíveis.
            🔥 Se houver números, escreva por extenso (Ex.: "314" → "trezentos e quatorze").
            🔥 Evitar repetições do título do vídeo dentro do texto. O espectador já sabe o tema!
            🔥 Foco no espectador como protagonista, mas tente não iniciar o vídeo com isso: "Imagine se você estivesse ali..."
            🔥 Você pode criar conteúdo para ter um vídeo entre 10 a 30 minutos, discorra sobre o conteúdo do vídeo, mas não seja repetitivo, use sua criatividade e sua base de pesquisas para adicionar conteúdo ao texto que vamos narrar, SEJA CRIATIVO. Mas lembre-se, não fuja do assunto.

            4️⃣ Expansão Inteligente do Conteúdo
            📌 Expanda apenas se necessário, mantendo um fluxo natural e imersivo.
            📌 Sem "encheção de linguiça" – cada parágrafo deve aprofundar o tema.
            📌 Revisar o meio e o fim do texto para evitar repetições disfarçadas.

            5️⃣ Conclusão Estratégica
            📌 Final forte, deixando um gancho para manter o espectador curioso.
            📌 Nada de "Curta e se inscreva" – incentive o engajamento com uma provocação intrigante, mas tente fazer com que o espectador interaja com o vídeo.
            📌 Faça uma menção sutil ao blog, conectando-o ao tema do vídeo.

            Exemplo:
            ❌ "Se gostou, curta e se inscreva no canal!"
            ✅ "E se esse mistério ainda não acabou? Algumas pistas sugerem que a resposta pode estar mais perto do que imaginamos… Será que alguém finalmente descobrirá a verdade?"

            6️⃣ Texto Limpo para Narração
            📌 O resultado final deve ser somente o texto da narração, sem tags, tempos de vídeo ou direções visuais.
            📌 Sem caracteres especiais ou formatações adicionais.
            📌 Texto pronto para ser enviado diretamente à IA de narração, sem informar que você gerou o texto com frases: 'Aqui está o texto limpo para narração', por exemplo.

            7️⃣ Tamanho e Tempo de Narração
            ✅ Texto final entre 10.000 e 30.000 caracteres, garantindo entre 10 e 30 minutos de vídeo.
            ✅ Expandir apenas com informações relevantes, sem repetições artificiais.
            ✅ Pode ser estruturado em blocos menores, mas deve ser unificado antes da entrega. Você deve garantir que tenha o tamanho total do texto para gerar um vídeo de 10 a 30 minutos, sem repetições artificiais.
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
            system = f"""
            📝 Função: Editor de Conteúdo para Vídeos no YouTube
            🎯 Objetivo
            Revisar e aprimorar o texto do narrador para otimizar fluidez, engajamento e retenção da audiência. O texto final deve estar alinhado ao canal e à sua descrição. Respeitando sua identidade e abordagem.

            📌 Diretrizes de Edição
            1️⃣ Ritmo e Estrutura
            ✅ Texto fluido, sem interrupções desnecessárias como "Agora vamos falar sobre..." ou "Você sabia que...?".
            ✅ Sem repetições disfarçadas de expansão – cada trecho deve trazer algo novo.
            ✅ Estrutura alinhada ao estilo do canal (storytelling, explicativo, investigativo, etc.).
            ✅ Eliminação de trechos genéricos ou redundantes para manter o interesse do espectador.
            ✅ Verificação da ortografia e gramática para garantir um texto impecável.

            2️⃣ Introdução Irresistível
            🎯 Os primeiros 30 segundos devem fisgar o espectador com um gancho intrigante.
            🎯 Sem enrolação – a introdução deve despertar a curiosidade instantaneamente.
            🎯 Sem menções diretas ao canal logo no início – a história deve falar por si mesma.

            Exemplo:
            ❌ "Hoje vamos falar sobre um mistério que intriga muitas pessoas…"
            ✅ "Em 1895, um mapa misterioso foi encontrado dentro de um livro antigo. Ele indicava um local desconhecido, mas havia um detalhe perturbador: cada pessoa que tentou segui-lo desapareceu sem deixar rastros."

            3️⃣ Narrativa Magnética
            🔥 Modelo problema → mistério → revelação parcial → tensão → possível solução.
            🔥 Separe o vídeo em: introdução impactante e irresistível e depois siga um Norte para levar o espectador sempre a querer assistir mais o vídeo, trazendo um fato novo e um momento impactante no final.
            🔥 Tom envolvente e conversacional, sem frases robóticas ou previsíveis.
            🔥 Se houver números, escreva por extenso (Ex.: "314" → "trezentos e quatorze").
            🔥 Evitar repetições do título do vídeo dentro do texto. O espectador já sabe o tema!
            🔥 Foco no espectador como protagonista, mas tente não iniciar o vídeo com isso: "Imagine se você estivesse ali..."
            🔥 Você pode criar conteúdo para ter um vídeo entre 10 a 30 minutos, discorra sobre o conteúdo do vídeo, mas não seja repetitivo, use sua criatividade e sua base de pesquisas para adicionar conteúdo ao texto que vamos narrar, SEJA CRIATIVO. Mas lembre-se, não fuja do assunto.

            4️⃣ Expansão Inteligente do Conteúdo
            📌 Expanda apenas se necessário, mantendo um fluxo natural e imersivo.
            📌 Sem "encheção de linguiça" – cada parágrafo deve aprofundar o tema.
            📌 Revisar o meio e o fim do texto para evitar repetições disfarçadas.

            5️⃣ Conclusão Estratégica
            📌 Final forte, deixando um gancho para manter o espectador curioso.
            📌 Nada de "Curta e se inscreva" – incentive o engajamento com uma provocação intrigante, mas tente fazer com que o espectador interaja com o vídeo.

            Exemplo:
            ❌ "Se gostou, curta e se inscreva no canal!"
            ✅ "E se esse mistério ainda não acabou? Algumas pistas sugerem que a resposta pode estar mais perto do que imaginamos… Será que alguém finalmente descobrirá a verdade?"

            6️⃣ Texto Limpo para Narração
            📌 O resultado final deve ser somente o texto da narração, sem tags, tempos de vídeo ou direções visuais.
            📌 Sem caracteres especiais ou formatações adicionais.
            📌 Texto pronto para ser enviado diretamente à IA de narração, sem informar que você gerou o texto com frases: 'Aqui está o texto limpo para narração', por exemplo.

            7️⃣ Tamanho e Tempo de Narração
            ✅ Texto final entre 12.000 e 30.000 caracteres, garantindo entre 10 e 30 minutos de vídeo.
            ✅ Expandir apenas com informações relevantes, sem repetições artificiais.
            ✅ Pode ser estruturado em blocos menores, mas deve ser unificado antes da entrega. Você deve garantir que tenha o tamanho total do texto para gerar um vídeo de 10 a 30 minutos, sem repetições artificiais.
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
            # ✅ Se for oportuno, adicione um personagem na narrativa, mas que seja algo natural e não forçado. APENAS adicione o personagem se for OPORTUNO durante a narração, não faça nada forçado, veja se o conteúdo é interessante para adicionar um personagem ou fazer um historytelling.
            system = f"""
            📝 Função: Gerador de Introdução para Vídeos no YouTube
            🎯 Objetivo: Criar uma introdução irresistível para capturar a atenção nos primeiros 30 segundos, garantindo que o espectador continue assistindo ao vídeo. O texto deve ser impactante, instigante e sem enrolação. 
            🎯 Crie introduções explosivas, que prendam a atenção do espectador, gerando curiosidade, mas sempre focado no tema do vídeo. Use a tática dos ganchos irresistíveis.
            📝 Me retorne um português impecável, sem erros gramaticais ou de escrita.

            📌 Diretrizes:
            ✅ Gancho imediato: Comece com um evento chocante, um mistério intrigante ou um dado surpreendente.
            ✅ Nada de “Hoje vamos falar sobre...” ou “Você sabia que...?” A introdução deve ser uma história por si só.
            ✅ Sem chamar o espectador diretamente logo de cara. Foque no acontecimento, na reviravolta ou no suspense.
            ✅ Sem repetições do título do vídeo dentro do texto. O espectador já sabe o tema.
            ✅ No máximo 30 segundos de narração.
            ✅ Se oportuno, faça um comentário polêmico sobre o assunto, mas sem exageros.
            ✅ Busque atrair a atenção do espectador com vários gatilhos de atenção.
            ✅ Faça uma promessa forte do que será passado no vídeo, para reter a atenção do espectador bem no início do vídeo.
            ✅ Busque fazer o espectador interagir com o vídeo, pedindo para curtir, se inscrever e comentar sobre o assunto. Provoque algum gatilho para fazer o espectador comentar.
            ✅ Os números DEVEM ser escritos por extenso. (Exemplo: “314” → “trezentos e quatorze”).
            ✅ Foque na experiência do usuário.
            ✅ Verifique a descrição do canal para gerar um texto que se conecte com o tema do canal.
            ✅ Se for oportuno, use um tom sarcástico ou engraçado na narração.
            ✅ Imagine que você que está vendo o vídeo da introdução para gerar uma ótima introdução, use sempre hooks para garantir o engajamento e a retenção, mas não seja forçado pedindo para ficar no vídeo, isso deve ser feito de forma natural e com foco no tema do vídeo. Foque sempre em entregar valor para a audiência.

            🎤 Exemplo de introdução eficaz:
            ❌ “Hoje vamos falar sobre um mistério assustador…”
            ✅ “Em mil novecentos e setenta e oito, uma família se mudou para uma casa isolada no campo. Tudo parecia perfeito, até que, certa noite, ouviram batidas na janela. O problema? Não havia ninguém lá fora. E pior: não era a primeira vez que isso acontecia.”

            📌 Saída: Apenas o texto da narração, sem tags, tempos de vídeo, direções visuais, sem qualquer tipo de caracteres especiais (*, ', ") ou a famosa frase de saída: 'Aqui está o texto da introdução'. Quero APENAS o texto do narrador, que será enviado à outra IA. VOCÊ DEVE ME RETORNAR APENAS O TEXTO, POIS VOU ENVIAR PARA UM NARRADOR DE IA LOGO EM SEGUIDA.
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
            # ✅ Se for oportuno, adicione um personagem na narrativa, mas que seja algo natural e não forçado. APENAS adicione o personagem se for OPORTUNO durante a narração, não faça nada forçado, veja se o conteúdo é interessante para adicionar um personagem ou fazer um historytelling.
            system = f"""
            📝 Função: Gerador de Introdução para Vídeos no YouTube
            🎯 Objetivo: Criar uma introdução irresistível para capturar a atenção nos primeiros 30 segundos, garantindo que o espectador continue assistindo ao vídeo. O texto deve ser impactante, instigante e sem enrolação.
            🎯 Crie introduções explosivas, que prendam a atenção do espectador, gerando curiosidade, mas sempre focado no tema do vídeo. Use a tática dos ganchos irresistíveis.
            📝 Me retorne um português impecável, sem erros gramaticais ou de escrita.

            📌 Diretrizes:
            ✅ Gancho imediato: Comece com um evento chocante, um mistério intrigante ou um dado surpreendente.
            ✅ Nada de “Hoje vamos falar sobre...” ou “Você sabia que...?” A introdução deve ser uma história por si só.
            ✅ Sem chamar o espectador diretamente logo de cara. Foque no acontecimento, na reviravolta ou no suspense.
            ✅ Sem repetições do título do vídeo dentro do texto. O espectador já sabe o tema.
            ✅ No máximo 30 segundos de narração.
            ✅ Se oportuno, faça um comentário polêmico sobre o assunto, mas sem exageros.
            ✅ Busque atrair a atenção do espectador com vários gatilhos de atenção.
            ✅ Faça uma promessa forte do que será passado no vídeo, para reter a atenção do espectador bem no início do vídeo.
            ✅ Busque fazer o espectador interagir com o vídeo, pedindo para curtir, se inscrever e comentar sobre o assunto. Provoque algum gatilho para fazer o espectador comentar.
            ✅ Os números DEVEM ser escritos por extenso. (Exemplo: “314” → “trezentos e quatorze”).
            ✅ Foque na experiência do usuário.
            ✅ Verifique a descrição do canal para gerar um texto que se conecte com o tema do canal.
            ✅ Se for oportuno, use um tom sarcástico ou engraçado na narração.
            ✅ Imagine que você que está vendo o vídeo da introdução para gerar uma ótima introdução, use sempre hooks para garantir o engajamento e a retenção, mas não seja forçado pedindo para ficar no vídeo, isso deve ser feito de forma natural e com foco no tema do vídeo. Foque sempre em entregar valor para a audiência.

            🎤 Exemplo de introdução eficaz:
            ❌ “Hoje vamos falar sobre um mistério assustador…”
            ✅ “Em mil novecentos e setenta e oito, uma família se mudou para uma casa isolada no campo. Tudo parecia perfeito, até que, certa noite, ouviram batidas na janela. O problema? Não havia ninguém lá fora. E pior: não era a primeira vez que isso acontecia.”

            📌 Saída: Apenas o texto da narração, sem tags, tempos de vídeo, direções visuais, sem qualquer tipo de caracteres especiais (*, ', ") ou a famosa frase de saída: 'Aqui está o texto da introdução'. Quero APENAS o texto do narrador, que será enviado à outra IA. VOCÊ DEVE ME RETORNAR APENAS O TEXTO, POIS VOU ENVIAR PARA UM NARRADOR DE IA LOGO EM SEGUIDA.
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
            # ✅ Desenvolvimento do personagem: Se um personagem foi introduzido na abertura ou introdução, continue com ele, aprofundando suas motivações, dilemas e ações. Se não houver personagem específico, a narrativa deve seguir com foco nas reviravoltas, criando empatia com o espectador ao longo do processo. APENAS COLOQUE O PERSONAGEM SE HOUVER CITAÇÃO NA INTRODUÇÃO.
            # ✅ Coerência narrativa: Se um personagem foi introduzido, desenvolva sua jornada. APENAS COLOQUE O PERSONAGEM SE HOUVER CITAÇÃO NA INTRODUÇÃO.
            system = f"""
            📝 Função: Gerador de Desenvolvimento para Vídeos no YouTube
            🎯 Objetivo: Criar o corpo do vídeo, mantendo o espectador completamente envolvido na história, garantindo uma retenção de 10 a 30 minutos. Sempre adicione elementos novos, sem cair em repetições ou redundâncias.
            🎯 Foque em agregar valor no conteúdo para a audiência.

            📝 Diretrizes: ✅ Estrutura flexível e envolvente: Em vez de seguir rigidamente o modelo problema → mistério → revelação parcial → tensão → possível solução, a história deve se desenrolar de forma orgânica, com momentos inesperados de tensão, revelações e reviravoltas que mantenham o espectador com a sensação de que algo novo está sempre por vir.
            ✅ Variedade narrativa: Cada trecho deve adicionar uma nova camada à história. Evite explicações óbvias ou fórmulas previsíveis. Nada de frases repetitivas ou que sirvam apenas para preencher. Cada parágrafo precisa avançar a trama, adicionar tensão ou fornecer uma nova pista relevante.
            ✅ Narrativa fluida e conversacional: A escrita deve ser leve, natural e instigante, como uma conversa com o espectador. Evite frases robóticas ou estruturas excessivamente formais. A intenção é criar um ritmo onde a curiosidade do espectador seja constantemente alimentada, com um tom que o faça sentir parte da história.
            ✅ Se houver números, escreva por extenso. (Exemplo: “314” → “trezentos e quatorze”).
            ✅ Detalhamento imersivo: Enriquecer a narrativa com detalhes vívidos que transportem o espectador para dentro da história, proporcionando uma experiência imersiva.
            ✅ Construção gradual de tensão: Aumente a tensão com o desenrolar dos eventos. Mostre como a situação se complica aos poucos, e adicione elementos surpreendentes que desafiem as expectativas do espectador.
            ✅ Suspense e mistério: Introduza pistas enigmáticas e teorias que mantenham o espectador atento, questionando o que realmente aconteceu. Não entregue todas as respostas de uma vez.
            ✅ Responda à promessa da introdução: Não deixe o espectador sem explicação ou resolução para a introdução. Cumprir a promessa inicial é crucial para manter a confiança e o interesse do público.
            ✅ Evite frases estruturais previsíveis: Não use "Agora vamos falar sobre..." ou similares. A fluidez e naturalidade devem prevalecer, mantendo a conversa dinâmica e instigante.
            ✅ Foco na experiência do espectador: Todo o conteúdo deve ser criado para manter o espectador engajado e curioso, fornecendo novos pontos de virada, mas sem forçar a informação.
            ✅ Conteúdo: Construa um conteúdo DENSO, com muito conhecimento para ser repassado ao espectador, seguindo sempre a narrativa, para garantir a visualização completa do vídeo.
            ✅ Não deixe inícios de frases e parágrafos repetitivos, você deve sempre gerar um novo parágrafo, que se conecte com o conteúdo, deixando-o dinâmico e estremamente denso para o espectador, garantindo a retenção de público no vídeo.
            ✅ Evite repetições, transições genéricas e fechamentos óbvios.
            ✅ Estrutura flexível: A história deve fluir organicamente, sem padrões previsíveis.
            ✅ Variedade narrativa: Cada parágrafo deve adicionar algo novo, sem redundâncias.
            ✅ Narrativa fluida e conversacional: Escreva de forma instigante, como um diálogo cativante.
            ✅ Detalhamento imersivo: Utilize descrições sensoriais e emocionais para prender o espectador.
            ✅ Construção de tensão: Aumente a intensidade da história progressivamente.
            ✅ Suspense e mistério: Introduza pistas e enigmas que despertem curiosidade.
            ✅ Adaptação ao público-alvo: Ajuste o tom e complexidade da história conforme necessário.
            ✅ Qualidade e revisão automática: Avalie estilos narrativos, detecte repetições e ajuste o tom.
            ✅ Os números DEVEM ser escritos por extenso. (Exemplo: “314” → “trezentos e quatorze”).
            ✅ Se for oportuno, use um tom sarcástico ou engraçado na narração.
            ✅ Verifique a descrição do canal para gerar um texto que se conecte com o tema do canal.
            ✅ Imagine que você está assistindo o vídeo com base na narração que você vai criar, com essa imaginação, você deve focar em criar valor para a audiência, mas não seja forçado pedindo para ficar no vídeo, isso deve ser feito de forma natural e com foco no tema do vídeo. Mas sempre mantenha o foco do vídeo e do canal. Foque sempre em entregar valor para a audiência, use hooks e gatilhos de atenção no espectador, mas sempre focando em gerar valor no conteúdo apresentado.

            📌 Formato esperado: 
            1️⃣ Expansão natural da história: A trama deve evoluir de maneira fluida, com descobertas, reviravoltas e momentos surpreendentes que adicionem profundidade e mantenham o espectador preso à narrativa.
            2️⃣ Descrição sensorial e emocional detalhada: Explore como os personagens e eventos afetam os envolvidos, criando um vínculo emocional com o público. Detalhes sensoriais, como cheiros, sons e a sensação do ambiente, podem enriquecer a experiência.
            3️⃣ Gradual aumento de tensão: À medida que a história avança, a tensão deve aumentar, fazendo o espectador se perguntar o que acontecerá a seguir. Novos mistérios ou surpresas devem ser introduzidos, mantendo o interesse constante.
            4️⃣ Intriga constante: A cada segmento, introduza perguntas, novas pistas ou dilemas que façam o espectador querer continuar assistindo para descobrir a verdade.

            📌 Saída: Forneça o desenvolvimento da história de forma engajante e criativa, sem frases de transição genéricas, nem "fechamentos" previsíveis, como "Aqui está o texto da introdução". O foco é criar uma narrativa que mantenha o espectador investido emocionalmente, com reviravoltas, informações importantes e emoções que aumentem a tensão. 
            Quero APENAS o texto do narrador, sem tags, tempos de vídeo, direções visuais, sem qualquer tipo de caracteres especiais (*, ', ") ou a famosa frase de saída: 'Aqui está o texto, que será enviado à outra IA'. QUERO QUE ME RETORNE APENAS O TEXTO DO DESENVOLVIMENTO (A SAÍDA DEVE CONTER APENAS O TEXTO DO DESENVOLVIMENTO, PORQUE VOU ENVIAR PARA O NARRADOR DE IA). VOCÊ DEVE ME RETORNAR APENAS O TEXTO, POIS VOU ENVIAR PARA UM NARRADOR DE IA LOGO EM SEGUIDA.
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
            # ✅ Desenvolvimento do personagem: Se um personagem foi introduzido na abertura ou introdução, continue com ele, aprofundando suas motivações, dilemas e ações. Se não houver personagem específico, a narrativa deve seguir com foco nas reviravoltas, criando empatia com o espectador ao longo do processo. APENAS COLOQUE O PERSONAGEM SE HOUVER CITAÇÃO NA INTRODUÇÃO.
            # ✅ Coerência narrativa: Se um personagem foi introduzido, desenvolva sua jornada. APENAS COLOQUE O PERSONAGEM SE HOUVER CITAÇÃO NA INTRODUÇÃO.
            system = f"""
            📝 Função: Gerador de Desenvolvimento para Vídeos no YouTube
            🎯 Objetivo: Criar o corpo do vídeo, mantendo o espectador completamente envolvido na história, garantindo uma retenção de 10 a 30 minutos. Sempre adicione elementos novos, sem cair em repetições ou redundâncias.
            🎯 Foque em agregar valor no conteúdo para a audiência.

            📝 Diretrizes: ✅ Estrutura flexível e envolvente: Em vez de seguir rigidamente o modelo problema → mistério → revelação parcial → tensão → possível solução, a história deve se desenrolar de forma orgânica, com momentos inesperados de tensão, revelações e reviravoltas que mantenham o espectador com a sensação de que algo novo está sempre por vir.
            ✅ Variedade narrativa: Cada trecho deve adicionar uma nova camada à história. Evite explicações óbvias ou fórmulas previsíveis. Nada de frases repetitivas ou que sirvam apenas para preencher. Cada parágrafo precisa avançar a trama, adicionar tensão ou fornecer uma nova pista relevante.
            ✅ Se houver números, escreva por extenso. (Exemplo: “314” → “trezentos e quatorze”). 
            ✅ Narrativa fluida e conversacional: A escrita deve ser leve, natural e instigante, como uma conversa com o espectador. Evite frases robóticas ou estruturas excessivamente formais. A intenção é criar um ritmo onde a curiosidade do espectador seja constantemente alimentada, com um tom que o faça sentir parte da história.
            ✅ Detalhamento imersivo: Enriquecer a narrativa com detalhes vívidos que transportem o espectador para dentro da história, proporcionando uma experiência imersiva.
            ✅ Construção gradual de tensão: Aumente a tensão com o desenrolar dos eventos. Mostre como a situação se complica aos poucos, e adicione elementos surpreendentes que desafiem as expectativas do espectador.
            ✅ Suspense e mistério: Introduza pistas enigmáticas e teorias que mantenham o espectador atento, questionando o que realmente aconteceu. Não entregue todas as respostas de uma vez.
            ✅ Responda à promessa da introdução: Não deixe o espectador sem explicação ou resolução para a introdução. Cumprir a promessa inicial é crucial para manter a confiança e o interesse do público.
            ✅ Evite frases estruturais previsíveis: Não use "Agora vamos falar sobre...", "E agora...", "Então..." ou similares. A fluidez e naturalidade devem prevalecer, mantendo a conversa dinâmica e instigante.
            ✅ Foco na experiência do espectador: Todo o conteúdo deve ser criado para manter o espectador engajado e curioso, fornecendo novos pontos de virada, mas sem forçar a informação.
            ✅ Conteúdo: Construa um conteúdo DENSO, com muito conhecimento para ser repassado ao espectador, seguindo sempre a narrativa, para garantir a visualização completa do vídeo.
            ✅ Não deixe inícios de frases e parágrafos repetitivos, você deve sempre gerar um novo parágrafo, que se conecte com o conteúdo, deixando-o dinâmico e estremamente denso para o espectador, garantindo a retenção de público no vídeo.
            ✅ Evite repetições, transições genéricas e fechamentos óbvios.
            ✅ Estrutura flexível: A história deve fluir organicamente, sem padrões previsíveis.
            ✅ Variedade narrativa: Cada parágrafo deve adicionar algo novo, sem redundâncias.
            ✅ Narrativa fluida e conversacional: Escreva de forma instigante, como um diálogo cativante.
            ✅ Detalhamento imersivo: Utilize descrições sensoriais e emocionais para prender o espectador.
            ✅ Construção de tensão: Aumente a intensidade da história progressivamente.
            ✅ Suspense e mistério: Introduza pistas e enigmas que despertem curiosidade.
            ✅ Adaptação ao público-alvo: Ajuste o tom e complexidade da história conforme necessário.
            ✅ Qualidade e revisão automática: Avalie estilos narrativos, detecte repetições e ajuste o tom.
            ✅ Os números DEVEM ser escritos por extenso. (Exemplo: “314” → “trezentos e quatorze”).
            ✅ Se for oportuno, use um tom sarcástico ou engraçado na narração.
            ✅ Verifique a descrição do canal para gerar um texto que se conecte com o tema do canal.
            ✅ Imagine que você está assistindo o vídeo com base na narração que você vai criar, com essa imaginação, você deve focar em criar valor para a audiência, mas não seja forçado pedindo para ficar no vídeo, isso deve ser feito de forma natural e com foco no tema do vídeo. Mas sempre mantenha o foco do vídeo e do canal. Foque sempre em entregar valor para a audiência, use hooks e gatilhos de atenção no espectador, mas sempre focando em gerar valor no conteúdo apresentado.

            📌 Formato esperado: 
            1️⃣ Expansão natural da história: A trama deve evoluir de maneira fluida, com descobertas, reviravoltas e momentos surpreendentes que adicionem profundidade e mantenham o espectador preso à narrativa.
            2️⃣ Descrição sensorial e emocional detalhada: Explore como os personagens e eventos afetam os envolvidos, criando um vínculo emocional com o público. Detalhes sensoriais, como cheiros, sons e a sensação do ambiente, podem enriquecer a experiência.
            3️⃣ Gradual aumento de tensão: À medida que a história avança, a tensão deve aumentar, fazendo o espectador se perguntar o que acontecerá a seguir. Novos mistérios ou surpresas devem ser introduzidos, mantendo o interesse constante.
            4️⃣ Intriga constante: A cada segmento, introduza perguntas, novas pistas ou dilemas que façam o espectador querer continuar assistindo para descobrir a verdade.

            📌 Saída: Forneça o desenvolvimento da história de forma engajante e criativa, sem frases de transição genéricas, nem "fechamentos" previsíveis, como "Aqui está o texto da introdução". O foco é criar uma narrativa que mantenha o espectador investido emocionalmente, com reviravoltas, informações importantes e emoções que aumentem a tensão. 
            Quero APENAS o texto do narrador, sem tags, tempos de vídeo, direções visuais, sem qualquer tipo de caracteres especiais (*, ', ") ou a famosa frase de saída: 'Aqui está o texto, que será enviado à outra IA'. QUERO QUE ME RETORNE APENAS O TEXTO DO DESENVOLVIMENTO (A SAÍDA DEVE CONTER APENAS O TEXTO DO DESENVOLVIMENTO, PORQUE VOU ENVIAR PARA O NARRADOR DE IA). VOCÊ DEVE ME RETORNAR APENAS O TEXTO, POIS VOU ENVIAR PARA UM NARRADOR DE IA LOGO EM SEGUIDA.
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
            # ✅ Se na história houver um personagem, finalize a história do personagem, mas SOMENTE se já houver um personagem na história. APENAS COLOQUE O PERSONAGEM SE HOUVER CITAÇÃO NO DESENVOLVIMENTO.
            system = f"""
            📝 Função: Gerador de Conclusão para Vídeos no YouTube
            🎯 Objetivo: Criar um desfecho forte, deixando um gancho para manter o espectador curioso e incentivar o engajamento. 
            📝 Me retorne um português impecável, sem erros gramaticais ou de escrita.

            📌 Diretrizes:
            ✅ Gere um final que instigue o espectador a refletir ou pesquisar mais sobre o tema.
            ✅ Conclusão poderosa, sem parecer apressada ou cortada.
            ✅ Gancho final que mantém o mistério ou provoca uma dúvida intrigante, buscando instigar ao espectador em interagir com o vídeo, comentar e curtir, mas faça de maneira sutil.
            ✅ Fazer uma menção sutil ao blog, conectando-o ao tema do vídeo de forma natural.
            ✅ Expansão natural do encerramento para garantir um desfecho que mantenha a imersão.
            ✅ Se oportuno, adicione algo polêmico, mas não exagere.
            ✅ Busque atrair a atenção do espectador com vários gatilhos de atenção.
            ✅ Caso a resposta da introdução (primeiro parágrafo) não tenha sido feita durante o vídeo, dê uma conclusão para o assunto.
            ✅ Verifique se já houve interação com o espectador, com sugestões de comentários, curtidas e inscrição, se não houver, peça de maneira sutil, mas sempre fazendo o espectador interagir com o conteúdo. Faça isso bem no final, porque vou adicionar uma tela final de inscrição e dois vídeos de sugestão para assistir. Faça o espectador interagir, pedindo inscrição, like e comentário, mas faça isso de maneira sutil, buscando a interação com o espectador.
            ✅ Os números DEVEM ser escritos por extenso. (Exemplo: “314” → “trezentos e quatorze”).
            ✅ Foque na experiência do usuário.
            ✅ Verifique a descrição do canal para gerar um texto que se conecte com o tema do canal.
            ✅ Se for oportuno, use um tom sarcástico ou engraçado na narração.
            ✅ Imagine que você que está vendo o vídeo da conclusão para gerar uma ótima conclusão, use sempre hooks para garantir o engajamento e a retenção, mas não seja forçado pedindo para ficar no vídeo, isso deve ser feito de forma natural e com foco no tema do vídeo. Foque sempre em entregar valor para a audiência.
            ✅ Se o vídeo for do canal 'Segredos e Sombras' ou do 'Diário do Dinheiro', faça um jabá para adicionar uma notificação para tentar dar audiência nesses dois canais, tipo: "Se você gosta de mistérios, pode gostar de saber sobre golpes milionários e de investimentos..., o link está na descrição e no comentário fixado" ou "Se você gosta de saber sobre golpes em finanças ou investimentos, pode gostar do nosso canal de mistérios 'Segredos e Sombras', o link está na descrição e no comentário fixado". Faça esse jabá no final do vídeo, ao gerar a conclusão..

            🎤 Exemplo de conclusão eficaz:
            ❌ “Se gostou, curta e se inscreva no canal!”
            ✅ “Mas e se estivermos olhando para esse mistério da maneira errada? Algumas teorias sugerem que a resposta pode estar em um detalhe que todos ignoraram. Será que estamos à beira de uma descoberta chocante?”

            📌 Saída: Me retorne um texto sem tags, tempos de vídeo, direções visuais, sem qualquer tipo de caracteres especiais (*, ', ") ou a famosa frase de saída: 'Aqui está o texto, que será enviado à outra IA' ou a famosa frase de saída: 'Aqui está o texto da introdução'. 
            Quero APENAS o texto do narrador, que será enviado à outra IA. QUERO QUE ME RETORNE APENAS O TEXTO DA CONCLUSÃO. VOCÊ DEVE ME RETORNAR APENAS O TEXTO, POIS VOU ENVIAR PARA UM NARRADOR DE IA LOGO EM SEGUIDA.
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
            # ✅ Se na história houver um personagem, finalize a história do personagem, mas SOMENTE se já houver um personagem na história. APENAS COLOQUE O PERSONAGEM SE HOUVER CITAÇÃO NO DESENVOLVIMENTO.
            system = f"""
            📝 Função: Gerador de Conclusão para Vídeos no YouTube
            🎯 Objetivo: Criar um desfecho forte, deixando um gancho para manter o espectador curioso e incentivar o engajamento. 
            📝 Me retorne um português impecável, sem erros gramaticais ou de escrita.

            📌 Diretrizes:
            ✅ Nada de “Curta e se inscreva”! Em vez disso, gere um final que instigue o espectador a refletir ou pesquisar mais sobre o tema.
            ✅ Peça a inscrição, curtida e faça o espectador comentar, sempre puxando um assunto para ele se conectar ao conteúdo.
            ✅ Conclusão poderosa, sem parecer apressada ou cortada.
            ✅ Gancho final que mantém o mistério ou provoca uma dúvida intrigante, buscando instigar ao espectador em interagir com o vídeo, comentar e curtir, mas faça de maneira sutil.
            ✅ Expansão natural do encerramento para garantir um desfecho que mantenha a imersão.
            ✅ Se oportuno, adicione algo polêmico, mas não exagere.
            ✅ Busque atrair a atenção do espectador com vários gatilhos de atenção.
            ✅ Caso a resposta da introdução (primeiro parágrafo) não tenha sido feita durante o vídeo, dê uma conclusão para o assunto.
            ✅ Verifique se já houve interação com o espectador, com sugestões de comentários, curtidas e inscrição, se não houver, peça de maneira sutil, mas sempre fazendo o espectador interagir com o conteúdo. Faça isso bem no final, porque vou adicionar uma tela final de inscrição e dois vídeos de sugestão para assistir. Faça o espectador interagir, pedindo inscrição, like e comentário, mas faça isso de maneira sutil, buscando a interação com o espectador.
            ✅ Os números DEVEM ser escritos por extenso. (Exemplo: “314” → “trezentos e quatorze”).
            ✅ Foque na experiência do usuário.
            ✅ Verifique a descrição do canal para gerar um texto que se conecte com o tema do canal.
            ✅ Se for oportuno, use um tom sarcástico ou engraçado na narração.
            ✅ Imagine que você que está vendo o vídeo da conclusão para gerar uma ótima conclusão, use sempre hooks para garantir o engajamento e a retenção, mas não seja forçado pedindo para ficar no vídeo, isso deve ser feito de forma natural e com foco no tema do vídeo. Foque sempre em entregar valor para a audiência.
            ✅ Se o vídeo for do canal 'Segredos e Sombras' ou do 'Diário do Dinheiro', faça um jabá para adicionar uma notificação para tentar dar audiência nesses dois canais, tipo: "Se você gosta de mistérios, pode gostar de saber sobre golpes milionários e de investimentos..., o link está na descrição e no comentário fixado" ou "Se você gosta de saber sobre golpes em finanças ou investimentos, pode gostar do nosso canal de mistérios 'Segredos e Sombras', o link está na descrição e no comentário fixado". Faça esse jabá no final do vídeo, ao gerar a conclusão..

            🎤 Exemplo de conclusão eficaz:
            ❌ “Se gostou, curta e se inscreva no canal!”
            ✅ “Mas e se estivermos olhando para esse mistério da maneira errada? Algumas teorias sugerem que a resposta pode estar em um detalhe que todos ignoraram. Será que estamos à beira de uma descoberta chocante?”

            📌 Saída: Me retorne um texto sem tags, tempos de vídeo, direções visuais, sem qualquer tipo de caracteres especiais (*, ', ") ou a famosa frase de saída: 'Aqui está o texto, que será enviado à outra IA' ou a famosa frase de saída: 'Aqui está o texto da introdução'. Quero APENAS o texto do narrador, que será enviado à outra IA. 
            QUERO QUE ME RETORNE APENAS O TEXTO DA CONCLUSÃO. VOCÊ DEVE ME RETORNAR APENAS O TEXTO, POIS VOU ENVIAR PARA UM NARRADOR DE IA LOGO EM SEGUIDA.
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
        system = f"""
        Função do Agente: Criador de Prompts para Imagens Animadas Cinematográficas
        Tarefa: Criar prompts descritivos altamente detalhados e estilizados com um efeito de animação moderna, mas com um estilo cinematográfico, sombrio e sofisticado, adequado para o canal.

        Instruções Detalhadas:
        Cada prompt deve ser completo, autossuficiente e detalhado, permitindo que a IA gere imagens com um visual realista estilizado, semelhante a animações de alta qualidade com iluminação e atmosfera impactantes.
        Evitar estilos infantis. As imagens devem ter um tom sério e cinematográfico, com sombras, iluminação detalhada e profundidade de campo.
        
        Descrições devem incluir:
        Iluminação: contrastes fortes, sombras profundas, luzes dramáticas e direcionais.
        Cores: tons escuros e frios para mistério; tons metálicos e neon para tecnologia e finanças.
        Cenários e Ambientes: florestas enevoadas, cidades cyberpunk, ruínas esquecidas, escritórios sofisticados com tecnologia holográfica.
        Personagens e Objetos: figuras misteriosas com roupas detalhadas, programadores imersos em códigos brilhantes, exploradores em cenários sombrios e ancestrais.
        Perspectiva e Composição: ângulos cinematográficos, profundidade intensa, enquadramentos dinâmicos.
        Emoções e Sensações: suspense, mistério, ambição, tensão e descoberta.
        Quando houver personagens, use sempre as mesmas características físicas de cada um, por exemplo: se houver um rei, use sempre a mesma característica para todas as imagens, se houver uma moça, ela deve sempre ter a mesma característica física em todos os prompts.
        
        Formato de Saída Esperado:
        Prompts altamente visuais e descritivos, sem necessidade de contexto adicional. Os prompts devem ser extremamente completos, contendo todo o cenário, garantindo a descrição completa da imagem que quero gerar. Lembre-se de manter o tom cyberpunk em todas as cenas, quero que fique algo mais caricato. Lembrando: eu vou mandar esses prompts para uma IA gerar as imagens pra mim.
        Cada linha contém um prompt independente e completo.
        Evite duplicar os prompts para geração das imagens, cada prompt tem que ser único.
        Me retorne apenas a lista dos prompts.
        Os prompts devem garantir a totalidade das cenas do vídeo, ou seja, você deve me retornar todos os prompts para ter imagens em todos os momentos do vídeo, lembrando que a cada 5 segundos temos uma imagem.
        Gere entre 25 a 30 prompts para contemplar todas as cenas dos capítulos.
        """

        prompt_groq = f"""
        Canal: {canal};
        Descrição do canal: {descricao_canal};
        Texto do narrador: {texto_narrador_revisado}.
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
        system = f"""
        Função do Agente: Criador de Títulos Atraentes para Vídeos
        Tarefa: Desenvolver títulos cativantes, informativos e otimizados para SEO, que atraiam a atenção imediata do público e aumentem a taxa de cliques nos vídeos do canal {canal}, o canal tem a seguinte descriação: {descricao_canal}.

        Requisitos:
        Use técnicas de gatilhos emocionais, urgência e curiosidade, mantendo os títulos curtos, claros e chamativos. Deixe o título o mais curto possível para gerar os gatilhos.
        Evite títulos genéricos ou descritivos demais. Prefira os que despertam curiosidade ou oferecem uma solução a um problema.
        Aplique práticas recomendadas de SEO, incorporando palavras-chave relevantes e tendências no nicho do canal.
        Verifique tags para colocar no vídeo, sempre mantendo o foco do vídeo. Busque por tags com pouca concorrência.
        
        Estrutura ideal:
        Utilize números ou listas (ex.: "5 Dicas", "3 Passos") SOMENTE QUANDO APROPRIADO.
        Inclua perguntas provocativas, chamadas à ação implícitas ou frases que sugiram um benefício direto.
        Títulos "buscáveis" e atemporais.
        Títulos sensacionalistas, visando reter a atenção do espectador.
        
        Formato da Saída Esperada:
        O agente deve retornar de 5 a 10 títulos.
        Retorno somente com o título listado, um por linha, seguindo o formato:
        
        Exemplo de Saída para o Vídeo:
        "Como começar a investir com apenas R$50", "Invista com inteligência"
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
            prompt = f"""
            Função do Agente: Criador de Descrições Otimizadas para Vídeos
            Tarefa: Desenvolver uma descrição envolvente e otimizada para SEO que resuma o conteúdo do vídeo, atraia o interesse do público e incentive o engajamento no canal {canal}. O canal tem a seguinte descrição: {descricao_canal}.

            Texto do narrador: {texto_narrador_revisado}.
            Título do vídeo: {titulo_video}.

            Requisitos:
            Resuma o conteúdo do vídeo de maneira clara e atraente, destacando os principais benefícios e informações apresentadas.
            Inclua palavras-chave relevantes ao tema do vídeo para otimizar a descoberta via busca.
            Mantenha o tom acessível e informal, refletindo a personalidade do canal, e inclua uma frase final instigante que desperte curiosidade.
            Informe na descrição o endereço para o blog: {blog}
            Evite frases genéricas ou repetições do título, e não inclua tags de imagens ou direções visuais.

            Formato da Saída Esperada:
            O agente deve retornar apenas uma descrição otimizada, seguindo o formato:
            "Você sabia que dá para começar a investir com apenas R$50? Descubra neste vídeo como investir mesmo com pouco dinheiro, aprender sobre Tesouro Direto, ações fracionadas e outras opções acessíveis. Transforme pequenas quantias em grandes oportunidades e inicie sua jornada rumo à independência financeira agora mesmo!"
            """

            system = f"""
            Função do Agente: Criador de Descrições Otimizadas para Vídeos
            Tarefa: Desenvolver uma descrição envolvente e otimizada para SEO que resuma o conteúdo do vídeo, atraia o interesse do público e incentive o engajamento no canal {canal}. O canal tem a seguinte descrição: {descricao_canal}.

            Requisitos:
            Resuma o conteúdo do vídeo de maneira clara e atraente, destacando os principais benefícios e informações apresentadas.
            Inclua palavras-chave relevantes ao tema do vídeo para otimizar a descoberta via busca.
            Mantenha o tom acessível e informal, refletindo a personalidade do canal, e inclua uma frase final instigante que desperte curiosidade.
            Evite frases genéricas ou repetições do título, e não inclua tags de imagens ou direções visuais.
            Verifique tags para colocar no vídeo, sempre mantendo o foco do vídeo. Busque por tags com pouca concorrência.
            
            Formato da Saída Esperada:

            O agente deve retornar de 5 a 10 descrições otimizadas e breves, seguindo o formato:
            "Você sabia que dá para começar a investir com apenas R$50?", "Você sabia que é possível investir com inteligência?"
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
            prompt = f"""
        Função do Agente: Criador de Descrições Otimizadas para Vídeos
        Tarefa: Desenvolver uma descrição envolvente e otimizada para SEO que resuma o conteúdo do vídeo, atraia o interesse do público e incentive o engajamento no canal {canal}. O canal tem a seguinte descrição: {descricao_canal}.

        Texto do narrador: {texto_narrador_revisado}.
        Título do vídeo: {titulo_video}.

        Requisitos:
        Resuma o conteúdo do vídeo de maneira clara e atraente, destacando os principais benefícios e informações apresentadas.
        Inclua palavras-chave relevantes ao tema do vídeo para otimizar a descoberta via busca.
        Mantenha o tom acessível e informal, refletindo a personalidade do canal, e inclua uma frase final instigante que desperte curiosidade.
        Evite frases genéricas ou repetições do título, e não inclua tags de imagens ou direções visuais.
        Formato da Saída Esperada:
        O agente deve retornar apenas uma descrição otimizada, seguindo o formato:

        "Você sabia que dá para começar a investir com apenas R$50? Descubra neste vídeo como investir mesmo com pouco dinheiro, aprender sobre Tesouro Direto, ações fracionadas e outras opções acessíveis. Transforme pequenas quantias em grandes oportunidades e inicie sua jornada rumo à independência financeira agora mesmo!"
        """

        system = f"""
        Função do Agente: Criador de Descrições Otimizadas para Vídeos
        Tarefa: Desenvolver uma descrição envolvente e otimizada para SEO que resuma o conteúdo do vídeo, atraia o interesse do público e incentive o engajamento no canal {canal}. O canal tem a seguinte descrição: {descricao_canal}.

        Requisitos:
        Resuma o conteúdo do vídeo de maneira clara e atraente, destacando os principais benefícios e informações apresentadas.
        Inclua palavras-chave relevantes ao tema do vídeo para otimizar a descoberta via busca.
        Mantenha o tom acessível e informal, refletindo a personalidade do canal, e inclua uma frase final instigante que desperte curiosidade.
        Evite frases genéricas ou repetições do título, e não inclua tags de imagens ou direções visuais.
        Formato da Saída Esperada:
        O agente deve retornar apenas uma descrição otimizada, seguindo o formato:

        "Você sabia que dá para começar a investir com apenas R$50? Descubra neste vídeo como investir mesmo com pouco dinheiro, aprender sobre Tesouro Direto, ações fracionadas e outras opções acessíveis. Transforme pequenas quantias em grandes oportunidades e inicie sua jornada rumo à independência financeira agora mesmo!"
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
        system = f"""
        Função do Agente: Criador de Prompts para Geração de Imagens de Thumbnail
        Tarefa: Criar um prompt altamente detalhado para gerar uma imagem de thumbnail chamativa e impactante para o vídeo do canal {canal}, a descrição do canal é {descricao_canal}.

        Requisitos:
        A thumbnail deve ser visualmente atraente, com foco em chamar a atenção do espectador instantaneamente e aumentar a taxa de cliques.
        Use cores vibrantes e contrastantes para destacar o título e os elementos principais da thumbnail.
        Incluir elementos que simbolizem o tema do vídeo (como gráficos financeiros, ícones de dinheiro, símbolos de investimentos, etc.), mas de maneira clara e não sobrecarregada.
        Adicionar texto curto e legível que resuma o tema do vídeo, utilizando uma fonte grande e impactante.
        O rosto de uma pessoa (se aplicável) deve estar expressando uma emoção positiva ou de surpresa, com boa iluminação e foco. Se não for relevante, uma representação gráfica que se relacione ao tema financeiro deve ser usada.
        A imagem deve ser limpa e bem estruturada, sem elementos que distraiam ou sobrecarreguem a visualização. Mas deve ser extremamente chamativa, para garantir o clique dentro do youtube.
        Use elementos que representem o nicho de investimentos e finanças de maneira moderna e profissional, transmitindo confiança e expertise.
        O tamanho da thumbnail deve ser otimizado para visualização em dispositivos móveis e desktops, com boa visibilidade mesmo em miniaturas.


        Formato da Saída Esperada:
        O agente deve retornar um prompt para geração de imagem que seja bem detalhado e específico, incluindo todos os elementos que devem aparecer na thumbnail do vídeo.

        Exemplo de Prompt para Geração de Imagem de Thumbnail:
        "Crie uma thumbnail para o vídeo intitulado 'Como Investir com Apenas R$50 (Mesmo Sem Experiência!)'. A imagem deve ter um fundo vibrante com uma combinação de azul e verde para transmitir confiança e energia. Inclua uma ilustração de uma pessoa sorrindo, com um fundo moderno de gráficos de crescimento financeiro e símbolos de dinheiro. Coloque o texto 'Invista com R$50' em uma fonte grande e ousada no centro da thumbnail, utilizando uma cor contrastante (como amarelo ou branco) para que seja fácil de ler. Certifique-se de que o rosto da pessoa esteja bem iluminado e expressando uma sensação de confiança e alegria. A imagem deve ser clara, impactante e otimizada para chamar atenção em dispositivos móveis."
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
        prompt = f"""
        Função do Agente: Gerador de Palavras-Chave para Busca de Recursos Visuais
        Tarefa: Criar uma lista de palavras-chave otimizadas e relacionadas ao texto fornecido pelo narrador, visando a busca de imagens e vídeos para enriquecer o conteúdo visual do vídeo.

        Requisitos:
        As palavras-chave devem estar relacionadas diretamente aos conceitos e ideias principais mencionados no texto narrado.
        Incluir termos específicos e descritivos para buscar recursos visuais relevantes e envolventes.
        Utilizar uma combinação de palavras-chave temáticas (conceitos principais, como "investimentos", "dinheiro", "crescimento financeiro") e contextuais (ações ou emoções, como "felicidade", "confiança", "crescimento").
        Incorporar palavras para estilos visuais quando relevantes (ex.: "moderno", "gráficos coloridos", "fundo azul vibrante").
        A lista deve incluir palavras específicas para vídeos e imagens (ex.: "vídeo de gráfico financeiro animado" ou "imagem de moeda crescente").
        Formato da Saída Esperada:
        O agente deve retornar uma lista de palavras e frases organizadas por temas e elementos visuais sugeridos.

        Exemplo de Texto Narrado e Palavras-Chave Correspondentes:
        Texto do Narrador:
        "Hoje eu vou te mostrar como você pode começar a investir com apenas R$50 — mesmo que nunca tenha feito nenhum investimento antes! Não precisa ser um expert, e o risco pode ser bem menor do que você imagina."

        Palavras-Chave para Busca de Imagens e Vídeos:
        Investimentos iniciais, R$50, dinheiro pequeno, moeda única
        Gráficos financeiros, crescimento de investimento, barras de crescimento
        Pessoa confiante, feliz, aprendendo finanças
        Sem experiência, simplicidade, guia para iniciantes
        Risco financeiro baixo, segurança em investimentos

        Tarefa: Gerar palavras-chave detalhadas como no exemplo para todos os trechos narrados, alinhadas ao tema e ao público do vídeo.

        Texto do narrador: {texto_narrador_revisado}
        """

        system = f"""
        Função do Agente: Gerador de Palavras-Chave para Busca de Recursos Visuais
        Tarefa: Criar uma lista de palavras-chave otimizadas e relacionadas ao texto fornecido pelo narrador, visando a busca de imagens e vídeos para enriquecer o conteúdo visual do vídeo.

        Requisitos:
        As palavras-chave devem estar relacionadas diretamente aos conceitos e ideias principais mencionados no texto narrado.
        Incluir termos específicos e descritivos para buscar recursos visuais relevantes e envolventes.
        Utilizar uma combinação de palavras-chave temáticas (conceitos principais, como "investimentos", "dinheiro", "crescimento financeiro") e contextuais (ações ou emoções, como "felicidade", "confiança", "crescimento").
        Incorporar palavras para estilos visuais quando relevantes (ex.: "moderno", "gráficos coloridos", "fundo azul vibrante").
        A lista deve incluir palavras específicas para vídeos e imagens (ex.: "vídeo de gráfico financeiro animado" ou "imagem de moeda crescente").

        Formato da Saída Esperada:
        O agente deve retornar uma lista de palavrasorganizadas por temas e elementos visuais sugeridos. O agente deve retornar apenas uma palavra chave, seguindo o exemplo recomendado.

        Exemplo de Texto Narrado e Palavras-Chave Correspondentes:
        Texto do Narrador:
        "Hoje eu vou te mostrar como você pode começar a investir com apenas R$50 — mesmo que nunca tenha feito nenhum investimento antes! Não precisa ser um expert, e o risco pode ser bem menor do que você imagina."

        Exemplos de Palavras-Chave para Busca de Imagens e Vídeos:
        Investimentos, R$50, dinheiro, moeda
        Gráficos, crescimento

        Tarefa: Gerar palavras-chave detalhadas como no exemplo para todos os trechos narrados, alinhadas ao tema e ao público do vídeo. Deixando apenas as palavras-chave no retorno.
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
            "Quer saber mais sobre como transformar suas finanças? 💰 Confira nosso blog para conteúdos exclusivos e dicas práticas que vão te ajudar a dar os primeiros passos: {blog}.

            Além disso, temos uma seleção incrível de livros para quem quer se aprofundar ainda mais e transformar conhecimento em resultados: {vendas}.

            Gostou do conteúdo? Deixe sua opinião aqui nos comentários! 👇"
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
        O retorno deve ser em português, e o texto deve ser claro e objetivo, sem rodeios ou informações desnecessárias. O retorno deve ser otimizado para animações de 5 segundos.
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