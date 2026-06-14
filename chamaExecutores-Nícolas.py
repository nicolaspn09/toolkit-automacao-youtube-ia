from criadorConteudo import acessa_resultados_criador
from curadorConteudo import acessa_resultados_curador
from criadorAudio import acessa_resultados_audio, gerar_prompts_imagens, gerar_titulo_video, gerar_descricao_video, gerar_thumbnail_video, gerar_textos_slides_video, gerar_palavras_chave_video, criar_prompt_blog, criar_comentario_fixado, editor_conteudo_narrador, deletar_informacoes, gerador_introducao, gerador_desenvolvimento, gerador_conclusao, criar_textos_animacoes
from geradorAudioElevenlabs import acessa_resultados_elevenlabs
from redimensionaImagem import redimensionar_imagem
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


def redimensionar_imagens(caminho_arquivo):
    # Exemplo de uso
    redimensionar_imagem(caminho_arquivos=rf"{caminho_arquivo}\Imagens")


def gerar_videos(tabela, caminho_arquivo):
    # Exemplo de uso
    gera_imagens_videos(tabela=tabela, caminho_arquivo=rf"{caminho_arquivo}\Imagens")


def criar_diretorio(tabela, caminho_arquivo):
    # Exemplo de uso
    caminho_arquivo_salvar, caminho_salvar_audio = cria_diretorio(tabela=tabela, caminho_arquivo=caminho_arquivo)

    return caminho_arquivo_salvar, caminho_salvar_audio


if __name__ == "__main__":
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


    # ### SEGREDOS E SOMBRAS
    # assunto = "mistério+terror+assombração"
    # canal = "Segredos e Sombras"
    # descricao_canal = f"""
    # No Segredos e Sombras, investiCOMPANY_NAME histórias sobrenaturais e casos reais esquecidos do do mundo profundo. De lendas urbanas desconhecidas a desaparecimentos misteriosos.
    # Todos os contos aqui presentes nunca foram antes desvendados, cada vídeo revela um novo mistério que desafia a lógica e a história. Aqui não exploramos os contos já populares, buscamos novas histórias nunca antes vistas, contando-as em formato de anime. Se você é fascinado por enigmas que nunca foram resolvidos, inscreva-se e embarque nessa jornada sombria!
    # Aqui nós exploramos nossa curiosidade e vamos muito além do que já foi contado!
    # Por trás de muitos mistérios, existem esquemas e segredos financeiros sombrios. No Diário do Dinheiro, você descobre o outro lado dessas histórias.
    # """
    # tabela = "segredos_e_sombras"
    # buscar_noticias = False
    # blog = None
    # id_voice = "luS7emxs7T0hCBde2NTQ" # Adriano (voz mais grave): hwnuNyWkl9DjdTFykrN6  |  # Will: luS7emxs7T0hCBde2NTQ
    # caminho_arquivo_salvar = rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Segredos e Sombras"
    # criar_conteudo = True
    # vendas = None
    # link_blog = None


    # ### DIÁRIO DO DINHEIRO
    # # assunto = "investimentos"
    # assunto = "mercado+financeiro+investimentos"
    # canal = "Diário do Dinheiro"
    # descricao_canal = f"""
    # 🚨 Bem-vindo ao Diário do Dinheiro – o canal que revela os maiores esquemas financeiros da história!

    # 💰 Golpes milionários, fraudes bancárias, crimes financeiros e esquemas que enganaram até bilionários. Aqui, você vai descobrir como esses golpes aconteceram, quem caiu neles e como evitar cair em armadilhas parecidas.

    # 🔍 Toda semana, um novo caso chocante:
    # ✔️ Os maiores golpes do mercado financeiro.
    # ✔️ Fraudes que enganaram bancos e investidores.
    # ✔️ Esquemas Ponzi e pirâmides financeiras desmascarados.
    # ✔️ Golpes digitais que podem afetar qualquer pessoa.

    # ⚠️ Se você quer proteger seu dinheiro e entender o lado obscuro das finanças, inscreva-se agora e ative o sininho!

    # 🎥 Vídeos novos toda semana!

    # Fraudes milionárias sempre escondem segredos obscuros… e alguns mistérios vão além do dinheiro. Descubra mais no Segredos e Sombras.

    # #golpesmilionarios #fraudesfinanceiras #crimesfinanceiros #golpistas #mercadofinanceiro #esquemasponzi #pirâmidefinanceira #segurançafinanceira
    # """
    # tabela = "diario_do_dinheiro"
    # buscar_noticias = False
    # blog = "diário do dinheiro.com"
    # id_voice = "36rVQA1AOIPwpA3Hg1tC"
    # caminho_arquivo_salvar =rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Diario do Dinheiro"
    # criar_conteudo = False
    # vendas = "https://mercadolivre.com/sec/2fMEa8c"
    # link_blog = "https://diariododinheiro.com/"

    ### LEGADO BRASILIS
    assunto = "história+brasil+legado+brasilis"
    canal = "Legado Brasilis"
    descricao_canal = f"""
    Você é um especialista em história do Brasil e redator criativo. Crie um roteiro detalhado para um vídeo de 10 minutos para o canal 'Legado Brasilis', que conta a história de um personagem ou evento marcante do Brasil. Aqui você deve buscar um tema que tenha relevância histórica e cultural, e que possa ser apresentado de forma envolvente e dinâmica. O vídeo deve ser voltado para o público jovem, com uma linguagem acessível e moderna, mas mantendo a precisão histórica.
    O tema deve ser algo que desperte a curiosidade e o interesse do público, como um personagem pouco conhecido, um evento histórico impactante ou uma curiosidade cultural, ou até então um personagem histórico conhecido, que mudou o rumo da história do país.
    
    O roteiro deve conter:
    Introdução cativante: Apresente o tema de forma breve, despertando curiosidade e utilizando uma linguagem jovem e envolvente.

    Contextualização histórica: Explique o contexto do período, destacando fatos relevantes e curiosidades.

    Narrativa envolvente: Construa a história com um tom dinâmico, intercalando dados históricos com elementos que conectem o passado ao presente.

    Elementos visuais e transições: Sugira momentos para inserir imagens, gráficos ou clipes de apoio que reforcem o conteúdo.

    Call to Action: Inclua uma seção no final incentivando o espectador a curtir, comentar e se inscrever, fazendo perguntas para gerar engajamento (por exemplo, "Qual parte dessa história mais te surpreendeu?").

    Conclusão: Resuma os pontos principais e reforce a relevância do tema para o entendimento da identidade cultural do Brasil.

    O roteiro deve ser em português, com uma linguagem informal, moderna e acessível, mantendo precisão histórica e um tom que engaje o público jovem.
    """
    tabela = "legado_brasilis"
    buscar_noticias = False
    blog = None
    id_voice = "luS7emxs7T0hCBde2NTQ" # Adriano (voz mais grave): hwnuNyWkl9DjdTFykrN6  |  # Will: luS7emxs7T0hCBde2NTQ
    caminho_arquivo_salvar = rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Legado Brasilis"
    criar_conteudo = True
    vendas = None
    link_blog = None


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