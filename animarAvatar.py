import subprocess
from moviepy import *
import os

# Função para animar a boca do avatar com Wav2Lip
def animar_avatar_wav2lip(imagem_avatar, audio_narrador, caminho_saida):
    comando = [
        "python", rf"C:\Users\nicol\OneDrive\Cursos online\Treinamento Python - Hashtag\Códigos\Youtube\Wav2Lip-master\inference.py",  # Caminho para o Wav2Lip
        "--checkpoint_path", "Wav2Lip/wav2lip.pth",  # Caminho para o modelo do Wav2Lip
        "--input_audio", audio_narrador,
        "--static_image", imagem_avatar,
        "--result_video", caminho_saida
    ]
    subprocess.run(comando)

# Função para criar o vídeo final com MoviePy
def criar_video_final(imagem_avatar, audio_narrador, caminho_saida):
    # Usar Wav2Lip para animar a boca do avatar
    animar_avatar_wav2lip(imagem_avatar, audio_narrador, caminho_saida)
    
    # Carregar o vídeo gerado pelo Wav2Lip
    video_clip = VideoFileClip(caminho_saida)
    
    # Adicionar o áudio original ao vídeo (caso não tenha sido embutido no Wav2Lip)
    audio = AudioFileClip(audio_narrador)
    video_clip = video_clip.set_audio(audio)
    
    # Definir a duração do vídeo
    video_clip = video_clip.set_duration(audio.duration)
    
    # Salvar o vídeo final
    video_clip.write_videofile("video_final.mp4", fps=24)

# Definir os caminhos dos arquivos
imagem_avatar = rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Segredos e Sombras\Automação\Avatar.png"  # Caminho para a imagem do avatar
audio_narrador = rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Segredos e Sombras\7. O misterio do MH 370\Audio\O Misterio do Desaparecimento do Voo 370 da Malaysia Airlines.mp3"  # Caminho para o arquivo MP3 do narrador
caminho_saida = rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Segredos e Sombras\7. O misterio do MH 370\Video\Video.mp4"  # Caminho para o vídeo final

# Criar o vídeo
criar_video_final(imagem_avatar, audio_narrador, caminho_saida)