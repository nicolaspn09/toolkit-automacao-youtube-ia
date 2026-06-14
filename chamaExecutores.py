from criadorConteudo import acessa_resultados_criador
from curadorConteudo import acessa_resultados_curador
from criadorAudio import acessa_resultados_audio, gerar_prompts_imagens, gerar_titulo_video, gerar_descricao_video, gerar_thumbnail_video, gerar_textos_slides_video, gerar_palavras_chave_video, criar_prompt_blog, criar_comentario_fixado, editor_conteudo_narrador, deletar_informacoes, gerador_introducao, gerador_desenvolvimento, gerador_conclusao, criar_textos_animacoes
from geradorAudioElevenlabs import acessa_resultados_elevenlabs
from acessaPexxels import gera_imagens_videos
from criadorDiretorios import cria_diretorio
import time


def gerar_criacao(canal, descricao_canal, tabela, assunto=None, buscar_noticias=None, criar_conteudo=False):
    if assunto and buscar_noticias:
        acessa_resultados_criador(assunto=assunto, canal=canal, descricao_canal=descricao_canal, tabela=tabela, buscar_noticias=buscar_noticias, criar_conteudo=criar_conteudo)
    else:
        acessa_resultados_criador(canal=canal, descricao_canal=descricao_canal, tabela=tabela, criar_conteudo=criar_conteudo)


def gerar_curadoria(canal, descricao_canal, tabela):
    # Exemplo de uso
    acessa_resultados_curador(canal=canal, descricao_canal=descricao_canal, tabela=tabela)


def executar_criador_conteudo(canal, descricao_canal, tabela, link_blog=None, blog=None, vendas=None):
    if blog:
        acessa_resultados_audio(canal=canal, descricao_canal=descricao_canal, tabela=tabela, blog=blog)

    else:
        acessa_resultados_audio(canal=canal, descricao_canal=descricao_canal, tabela=tabela)

    time.sleep(60)

    # if link_blog:
    #     editor_conteudo_narrador(canal=canal, descricao_canal=descricao_canal, tabela=tabela, blog=link_blog)

    # else:
    #     editor_conteudo_narrador(canal=canal, descricao_canal=descricao_canal, tabela=tabela, blog=None)

    if link_blog:
        gerador_introducao(canal=canal, descricao_canal=descricao_canal, tabela=tabela, blog=link_blog)

        time.sleep(60)

        gerador_desenvolvimento(canal=canal, descricao_canal=descricao_canal, tabela=tabela, blog=link_blog)

        time.sleep(60)

        gerador_conclusao(canal=canal, descricao_canal=descricao_canal, tabela=tabela, blog=link_blog)

    else:
        gerador_introducao(canal=canal, descricao_canal=descricao_canal, tabela=tabela)

        time.sleep(60)

        gerador_desenvolvimento(canal=canal, descricao_canal=descricao_canal, tabela=tabela)

        time.sleep(60)

        gerador_conclusao(canal=canal, descricao_canal=descricao_canal, tabela=tabela)

    time.sleep(60)

    gerar_prompts_imagens(canal=canal, descricao_canal=descricao_canal, tabela=tabela)

    time.sleep(60)

    gerar_titulo_video(canal=canal, descricao_canal=descricao_canal, tabela=tabela)

    time.sleep(60)

    gerar_descricao_video(canal=canal, descricao_canal=descricao_canal, tabela=tabela, blog=blog)

    time.sleep(60)

    gerar_thumbnail_video(canal=canal, descricao_canal=descricao_canal, tabela=tabela)

    time.sleep(60)

    gerar_textos_slides_video(tabela=tabela)

    time.sleep(60)

    gerar_palavras_chave_video(tabela=tabela)

    time.sleep(60)

    criar_prompt_blog(tabela=tabela)

    time.sleep(60)

    criar_textos_animacoes(tabela=tabela)
    
    time.sleep(60)

    if link_blog and vendas:
        criar_comentario_fixado(tabela=tabela, blog=link_blog, vendas=vendas)

    elif link_blog:
        criar_comentario_fixado(tabela=tabela, blog=link_blog)

    else:
        criar_comentario_fixado(tabela=tabela)

    deletar_informacoes(tabela=tabela)


def gerar_audio(tabela, id_voice, caminho_arquivo_salvar):
    # Exemplo de uso
    caminho_arquivo = acessa_resultados_elevenlabs(tabela=tabela, id_voice=id_voice, caminho_arquivo=caminho_arquivo_salvar)

    return caminho_arquivo


def gerar_videos(tabela, caminho_arquivo):
    # Exemplo de uso
    gera_imagens_videos(tabela=tabela, caminho_arquivo=rf"{caminho_arquivo}\Imagens")


def criar_diretorio(tabela, caminho_arquivo):
    # Exemplo de uso
    caminho_arquivo_salvar, caminho_salvar_audio = cria_diretorio(tabela=tabela, caminho_arquivo=caminho_arquivo)

    return caminho_arquivo_salvar, caminho_salvar_audio


if __name__ == "__main__":
    ### GOLPE REVELADO
    assunto = "aviação+avião"
    canal = "Arquivo Crítico"
    # descricao_canal = f"""
    # GOLPE REVELADO: Investigação Infiltrada.

    # Eu entro na mente do golpista para que você não precise perder dinheiro.

    # Neste canal, eu não sou apenas uma vítima; eu sou o investigador que se infiltra nos esquemas. Eu respondo às mensagens suspeitas, eu clico nos links perigosos (em ambiente seguro) e eu converso com os criminosos para expor o "Playbook" (o roteiro) exato que eles usam.

    # O formato é "Infiltrado em Primeira Pessoa":
    # Eu narro a experiência de ter interagido com o golpe, dissecando a engenharia social, a pressão psicológica e a tecnologia usada contra nós.

    # Temas principais:
    # - Engenharia Social Reversa: Expondo a lábia do golpista.
    # - Análise Técnica: Como funcionam os apps falsos, as clonagens e os scripts de vendas fraudulentas.
    # - Casos Reais: Golpes que estão acontecendo AGORA no Brasil (PIX, WhatsApp, Renda Extra).

    # Objetivo: Transformar o medo em conhecimento tático. No final, eu sempre entrego a "Vacina": o passo a passo técnico para blindar seus dados.

    # Em vez de falar "Cuidado com x", faça um vídeo: "Abri o código de um Bot de Telegram de Golpe e olha o que eu achei".
    # Mostre (comborrando dados sensíveis) como a API falsa funciona, como o código é por trás. Isso gera curiosidade técnica e autoridade. As pessoas confiam em quem entende a "mágica" por trás do golpe.

    # BAIXE O EBOOK: O "MiniCOMPANY_NAME da Segurança" é a ferramenta oficial do canal para treinar seu cérebro contra fraudes. Link na descrição.
    # """

    descricao_canal = f"""
    Arquivo Crítico é um canal de Mini-Documentários Investigativos focado em desastres aéreos, falhas de engenharia mecânica/militar, panes sistêmicas globais e grandes colapsos tecnológicos. Focamos principalmente em desastres aéreos e falhas de engenharia mecânica/militar.
    Aqui não inventamos nomes de aviões, sempre são modelos reais e já existentes.
    O tom é de Thriller Forense, tenso, sério e focado nas consequências catastróficas da dependência humana excessiva e de processos operacionais falhos.
    Cada roteiro deve usar o gatilho da curiosidade ("E SE...?") e ser narrado estritamente em TERCEIRA PESSOA, como um perito onisciente que reconstrói a linha do tempo do colapso.
    """
    tabela = "golpe_revelado"
    buscar_noticias = True
    id_voice = "36rVQA1AOIPwpA3Hg1tC"
    caminho_arquivo_salvar = rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Golpe Revelado"
    criar_conteudo = False
    link_blog = None
    blog = None
    vendas = None
    # vendas = "https://mercadolivre.com/sec/2fMEa8c"



    ### GERA CONTEÚDOS
    print("Iniciou")

    # Gera o conteúdo
    gerar_criacao(assunto=assunto, canal=canal, descricao_canal=descricao_canal, tabela=tabela, buscar_noticias=buscar_noticias, criar_conteudo=criar_conteudo)

    print("Finalizou a criação")

    time.sleep(30)

    # Faz a curadoria do conteúdo
    gerar_curadoria(canal=canal, descricao_canal=descricao_canal, tabela=tabela)

    print("Finalizou a curadoria")

    time.sleep(30)

    # Executa o criador de conteúdo
    executar_criador_conteudo(canal=canal, descricao_canal=descricao_canal, tabela=tabela, blog=blog, link_blog=link_blog, vendas=vendas)

    print("Finalizou a criação do conteúdo do canal")

    time.sleep(30)

    # # Cria as pastas
    caminho_arquivo_salvar_diretorio, caminho_salvar_audio = criar_diretorio(tabela=tabela, caminho_arquivo=caminho_arquivo_salvar)

    print("Finalizou a criação dos diretórios")

    # time.sleep(5)

    # Executa a API do Pexels
    # gerar_videos(tabela=tabela, caminho_arquivo=rf"{caminho_arquivo_salvar}\{caminho_arquivo_salvar_diretorio}")

    # print("Finalizou a geração dos vídeos de suporte")

    # time.sleep(5)

    # # Gera o áudio
    # acessa_resultados_elevenlabs(tabela=tabela, caminho_salvar_audio=caminho_salvar_audio, id_voice=id_voice)

    # print("Finalizou a geração do áudio")

    print("Finalizou")

    
    # ### FREQUÊNCIA COMPANY_NAME
    # assunto = "videoCOMPANY_NAME"
    # canal = "Frequência COMPANY_NAME"
    # descricao_canal = f"""
    # Frequência COMPANY_NAME é o seu ponto de encontro para tudo sobre o universo dos videoCOMPANY_NAME! Se você é apaixonado por jogos e quer ficar sempre por dentro das últimas notícias, lançamentos e análises, este é o lugar certo. Trazemos o que há de mais relevante e intrigante no mundo dos COMPANY_NAME, descomplicando o conteúdo e trazendo curiosidades exclusivas para os COMPANY_NAME mais exigentes.
    # Aperte o play e entre na nossa Frequência para explorar juntos o que há de mais emocionante e inovador na indústria dos jogos!
    # """
    # tabela = "frequencia_COMPANY_NAME"
    # buscar_noticias = True
    # blog = None
    # id_voice = "36rVQA1AOIPwpA3Hg1tC"
    # caminho_arquivo_salvar = rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Frequencia COMPANY_NAME"
    # criar_conteudo = False
    # vendas = None
    # link_blog = None

    ### DIÁRIO DA IAUTOMAÇÃO
    # assunto = "artificial+intelligence+robotic+process+automation"
    # canal = "Diário da IAutomação"
    # descricao_canal = f"""
    # Bem-vindo ao Diário da IAutomação! 🚀

    # Aqui transformamos temas do cotidiano e notícias atuais em insights práticos sobre automação RPA (Robotic Process Automation) e Inteligência Artificial.

    # Exploramos como a tecnologia pode simplificar tarefas, otimizar processos e transformar negócios, sempre com uma abordagem descomplicada e conectada ao que acontece no mundo.

    # Inscreva-se e fique por dentro das tendências que estão moldando o futuro da automação e IA!
    # """
    # tabela = "diario_da_iautomacao"
    # buscar_noticias = True
    # blog = "diário da iautomação.com"
    # id_voice = "36rVQA1AOIPwpA3Hg1tC"
    # caminho_arquivo_salvar =rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Diario da IAutomacao"
    # criar_conteudo = False
    # vendas = "https://mercadolivre.com/sec/2fMEa8c"
    # link_blog = "https://diariodaiautomacao.com/"


    # ### DIÁRIO DO DINHEIRO
    # # assunto = "investimentos"
    # # descricao_canal = f"""
    # # Você já caiu ou quase caiu em um golpe? 

    # # Aqui no Golpe Revelado, desmascaramos os esquemas que enganaram milhões de pessoas no Brasil e no mundo. De pirâmides financeiras a fraudes digitais, revelamos como funcionam, quem são os envolvidos e como se proteger.

    # # Aqui contamos as histórias em primeira pessoa, como se o locutor estivesse caído no golpe.

    # # Vídeos semanais com histórias reais, investigação, análise e curiosidades sobre golpes famosos. Nossos vídeos são sempre atemporais, buscamos golpes que já são feitos há muitos anos.

    # # Proteja seu dinheiro. Conheça os bastidores da enganação.
    # # """
    # assunto = "mercado+financeiro+investimentos"
    # canal = "Golpe Revelado"
    # descricao_canal = f"""
    # Você já caiu — ou quase caiu — em um golpe?

    # No Golpe Revelado, desmascaramos os esquemas mais engenhosos que já enganaram milhões de pessoas no Brasil e no mundo. Aqui você descobre como funcionam fraudes como:

    # 🔹 Pirâmides financeiras
    # 🔹 Golpe do PIX e do WhatsApp
    # 🔹 Esquemas de falsas promessas de renda extra
    # 🔹 Fraudes bancárias e digitais

    # Tudo contado em histórias reais, na primeira pessoa, como se você estivesse ouvindo um amigo relatar como caiu no golpe. Narrativas envolventes com um toque sombrio e investigativo.

    # 📅 Novos vídeos toda semana.
    # 🎥 Formato estilo documentário curto.
    # 🕵️‍♂️ Informação, análise e curiosidades sobre golpes famosos e atemporais.

    # Proteja seu dinheiro. Conheça os bastidores da enganação.
    # Inscreva-se e fique à frente dos golpistas.
    # """
    # tabela = "diario_do_dinheiro"
    # buscar_noticias = False
    # blog = "diário do dinheiro.com"
    # id_voice = "36rVQA1AOIPwpA3Hg1tC"
    # caminho_arquivo_salvar =rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Diario do Dinheiro"
    # criar_conteudo = False
    # vendas = "https://mercadolivre.com/sec/2fMEa8c"
    # link_blog = "https://diariododinheiro.com/"

    
    # ### LEGADO BRASILIS
    # assunto = "história+brasil+legado+brasilis"
    # canal = "Legado Brasilis"
    # # descricao_canal = f"""
    # # Você é um especialista em história do Brasil e redator criativo. Crie um roteiro detalhado para um vídeo de 10 minutos para o canal 'Legado Brasilis', que conta a história de personagens importantes na história do Brasil ou eventos que mudaram o rumo do país. O roteiro deve conter:

    # # Introdução cativante: Apresente o tema de forma breve, despertando curiosidade e utilizando uma linguagem jovem e envolvente.

    # # Contextualização histórica: Explique o contexto do período, destacando fatos relevantes e curiosidades.

    # # Narrativa envolvente: Construa a história com um tom dinâmico, intercalando dados históricos com elementos que conectem o passado ao presente.

    # # Elementos visuais e transições: Sugira momentos para inserir imagens, gráficos ou clipes de apoio que reforcem o conteúdo.

    # # Call to Action: Inclua uma seção no final incentivando o espectador a curtir, comentar e se inscrever, fazendoperguntas para gerar engajamento (por exemplo, "Qual parte dessa história mais te surpreendeu?").

    # # Conclusão: Resuma os pontos principais e reforce a relevância do tema para o entendimento da identidade cultural do Brasil.

    # # O roteiro deve ser em português, com uma linguagem informal, moderna e acessível, mantendo precisão histórica e um tom que engaje o público jovem.
    # # """
    # descricao_canal = f"""
    # Salve! 

    # Você chegou ao Legado Brasilis, o canal onde a história do Brasil é contada de um jeito leve, direto e cheio de curiosidades que você provavelmente nunca ouviu na escola. 

    # Aqui a gente fala dos personagens e eventos que ajudaram a construir o país como ele é hoje. Tudo com uma pegada moderna, sem enrolação e com muito conteúdo massa pra quem curte entender de onde viemos.

    # Se você gosta de história, cultura e quer descobrir o lado mais incrível do Brasil, se inscreve e cola com a gente nessa viagem pelo tempo!
    # """
    # tabela = "legado_brasilis"
    # buscar_noticias = False
    # blog = None
    # id_voice = "luS7emxs7T0hCBde2NTQ" # Adriano (voz mais grave): hwnuNyWkl9DjdTFykrN6  |  # Will: luS7emxs7T0hCBde2NTQ
    # caminho_arquivo_salvar = rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Legado Brasilis"
    # criar_conteudo = True
    # vendas = None
    # link_blog = None
    

    
    # descricao_canal = f"""
    # No Segredos e Sombras, investiCOMPANY_NAME teorias da conspiração, histórias sobrenaturais, mistérios não resolvidos, civilizações desaparecidas, desaparecimentos misteriosos e casos esquecidos do Brasil.
    
    # Comentamos sobre:
    # -Teorias da conspiração;
    # -Mistérios não resolvidos;
    # -Casos esquecidos;
    # -Civilizações desaparecidas;    
    # -Relatos sobrenaturais;
    # -Desaparecimentos misteriosos. 
    
    # Os temas não são pesados, mas sim intrigantes e curiosos.
    # Cada vídeo revela um novo mistério que desafia a lógica e a história.

    # Se você é fascinado por enigmas que nunca foram resolvidos, inscreva-se e embarque nessa jornada sombria!
    # Aqui nós exploramos a nossa criatividade e vamos muito além do que já foi contado!

    # *Contamos casos reais que algum dia existiram, nós destrinchamos e contamos A VERDADE sobre os casos.*

    # Prepare-se para mergulhar em mistérios que desafiam a lógica e a razão, enquanto exploramos os contos mais intrigantes e curiosos que a história tem a oferecer.

    # Utilizamos o estilo narrativo, sombrio, envolvente, no estilo “Netflix documentário”.
    # """

    # descricao_canal = f"""
    # Você está pronto para descobrir os segredos mais obscuros e as conspirações que marcaram o Brasil? No Segredos e Sombras, vamos explorar as investigações policiais e as teorias da conspiração mais chocantes e casos reais de mistérios não resolvidos que vão fazer você questionar tudo o que sabe sobre a história brasileira.

    # Aqui, desvendamos o que está por trás dos acontecimentos mais misteriosos e polêmicos do Brasil, revelando verdades ocultas que as autoridades preferem esconder. Cada vídeo é uma viagem rumo ao desconhecido, onde nada é o que parece.

    # Comentamos sobre:
    # Teorias da conspiração: Investigações policiais e o que realmente aconteceu nas grandes reviravoltas da história do Brasil? Quais são os segredos ocultos por trás de governos, empresas e figuras poderosas?

    # Casos reais de desaparecimentos misteriosos: Pessoas que sumiram sem deixar rastro, com teorias sobre o que realmente aconteceu.

    # Enigmas históricos não resolvidos: Mistérios que desafiam a lógica e que ainda hoje permanecem sem explicação – desde acontecimentos militares até crimes nunca esclarecidos.

    # Relatos sobrenaturais e acontecimentos inexplicáveis: Fenômenos fantasmagóricos e inexplicáveis que acontecem no Brasil e que podem estar ligados a forças ocultas.

    # Mistérios e conspirações que marcaram o Brasil: A verdade por trás dos maiores escândalos e teorias que sacudiram o país, e como elas mudaram o rumo da nossa história.

    # Civilizações antigas e desaparecidas no território nacional: O que sabemos sobre as culturas antigas do Brasil? Seriam elas mais avançadas do que imaginamos? E o que foi escondido sobre elas?

    # Histórias sombrias que ficaram esquecidas pelo tempo: Casos e eventos tão macabros que foram apagados da memória coletiva, mas que precisam ser trazidos à tona para a verdade vir à luz.

    # Cada episódio revela uma nova teoria que desafia as versões oficiais e traz à tona histórias reais e desconhecidas, onde a verdade é mais sombria do que a ficção. Vamos explorar o que os poderosos tentam esconder e mostrar os mistérios que o Brasil carrega nas sombras de sua história.

    # Se você é fã de teorias secretas, mistérios nunca resolvidos e histórias reais de conspirações, este é o lugar para você. Inscreva-se agora e venha descobrir a verdade obscura por trás dos maiores enigmas do Brasil!

    # Aqui, nada é o que parece. A verdade está enterrada, e nós estamos aqui para desenterrá-la.
    # """
   
    
    # ### SEGREDOS E SOMBRAS
    # # descricao_canal = f"""
    # # Você está pronto para descobrir os mistérios mais sombrios do Brasil e do mundo?

    # # No Segredos e Sombras, exploramos casos reais, teorias da conspiração e acontecimentos inexplicáveis que desafiam a lógica e questionam tudo o que você sabe sobre a realidade.

    # # Dos mistérios enterrados na história do Brasil às conspirações globais que envolvem governos, seitas secretas e eventos ocultos, cada episódio revela uma nova peça desse quebra-cabeça sombrio.

    # # Aqui você encontra:
    # # Teorias da conspiração: O que está por trás dos acontecimentos que abalaram o mundo? Quais verdades foram escondidas da população?
    # # Casos reais de desaparecimentos e eventos inexplicáveis: Pessoas que sumiram, sociedades secretas e investigações que nunca tiveram respostas.
    # # Mistérios históricos: Acontecimentos, figuras e lugares que continuam envoltos em segredos, tanto no Brasil quanto em outros países.
    # # Relatos sobrenaturais: Experiências paranormais, rituais secretos e lendas assustadoras que podem ser mais reais do que parecem.
    # # Civilizações antigas e tecnologias perdidas: O que foi escondido da humanidade? O que o passado revela sobre nosso presente?
    # # Histórias sombrias esquecidas pelo tempo: Crimes, escândalos e segredos enterrados que voltam para assombrar.

    # # Se você gosta de mistérios baseados em fatos reais, documentários obscuros, investigações profundas e teorias que desafiam a verdade oficial, este é o canal para você.

    # # Contamos SEMPRE a história em perspectiva de primeira pessoa, com um personagem contando a história, como se estivéssemos contando para um amigo, com uma narrativa envolvente e sombria, no estilo “Netflix documentário”.
    # # """
    # assunto = "mistério+terror+assombração"
    # canal = "Segredos e Sombras"
    # descricao_canal = f"""
    # 🕯️ Você está pronto para explorar os mistérios que ninguém quer revelar?

    # No **Segredos e Sombras**, mergulhamos em histórias reais contadas em primeira pessoa — como se um amigo estivesse confidenciando algo que jamais deveria ser dito em voz alta.

    # Aqui, cada vídeo é uma experiência imersiva com narrativa cinematográfica e trilha sonora envolvente. E cada história é mais do que um relato: é uma jornada pelo desconhecido, onde a realidade e o sobrenatural se encontram. As histórias são reais e baseadas em fatos, com conteúdo focado em experiências, registros históricos ou acontecimentos documentados. Mas contadas de forma a prender a atenção do espectador, como se fosse um documentário da Netflix.

    # 👁️ O que você vai encontrar por aqui:
    # 🔹 Crônicas de sobrevivência e experiências inacreditáveis  
    # 🔹 Mistérios históricos que desapareceram dos livros  
    # 🔹 Relatos sobrenaturais e eventos inexplicáveis  
    # 🔹 Golpes silenciosos e conspirações modernas  
    # 🔹 Seitas secretas, símbolos perdidos e tecnologia esquecida

    # 📅 Novos vídeos toda semana  
    # 🎙️ Atmosfera + suspense + impacto emocional

    # **Se você ama histórias reais que desafiam a lógica e revelam o que está por trás da cortina, este canal é o seu refúgio.**  
    # Inscreva-se e descubra os segredos que o mundo tentou apagar.
    # """
    # tabela = "segredos_e_sombras"
    # buscar_noticias = False
    # blog = None
    # id_voice = "luS7emxs7T0hCBde2NTQ" # Adriano (voz mais grave): hwnuNyWkl9DjdTFykrN6  |  # Will: luS7emxs7T0hCBde2NTQ
    # caminho_arquivo_salvar = rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Segredos e Sombras"
    # criar_conteudo = False
    # vendas = None
    # link_blog = None



    # ### POR TRÁS DOS LIVROS
    # assunto = "mercado+financeiro+investimentos"
    # canal = "Por Trás dos Livros"
    # descricao_canal = f"""
    # Já teve a sensação de que um livro estava falando direto com você?

    # No Por Trás dos Livros, cada vídeo é um mergulho emocional e reflexivo — como se um amigo estivesse te contando o que sentiu ao ler uma história de um livro que mudou algo dentro dele.

    # Aqui, os resumos são contados em primeira pessoa, com sensibilidade e sem spoilers. Não revelamos o final, nem quebramos o mistério: compartilhamos apenas as ideias, sensações e aprendizados que realmente ficam com a gente depois da leitura. Mas nós não apenas resumimos livros, nós os vivemos. SEMPRE Citamos o livro (e ele sempre terá um vínculo com a história contada).

    # ***<important>O que você vai encontrar aqui:
    # Resumos curtos e profundos de livros que mexem com a mente e o coração;
    # Reflexões pessoais que despertam novos olhares sobre a vida;
    # Indicações de leitura que podem transformar seus dias.</important>

    # **Narrativa íntima. Conteúdo leve e jovem. Impacto duradouro.

    # Se você acredita que livros mudam vidas, este canal é o seu refúgio.

    # <important>Aqui os resumos tem entre 4 e 6 minutos de duração.</important>
    # """
    # tabela = "livros"
    # buscar_noticias = False
    # blog = None
    # id_voice = "36rVQA1AOIPwpA3Hg1tC"
    # caminho_arquivo_salvar =rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Por Tras dos Livros"
    # criar_conteudo = False
    # vendas = None
    # link_blog = None