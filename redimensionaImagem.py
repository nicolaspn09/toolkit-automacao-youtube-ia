# pip install opencv-contrib-python

import cv2
import os


def redimensionar_imagem(caminho_arquivos):
    # Carregar o modelo de super-resolução
    sr = cv2.dnn_superres.DnnSuperResImpl_create()
    sr.readModel(rf"C:\Users\nicol\OneDrive\Documentos\FSRCNN_x4\FSRCNN_x4.pb")  # Caminho para o modelo treinado
    sr.setModel("fsrcnn", 4)  # Usar FSRCNN com ampliação de 4x

    # Caminho para o diretório onde as imagens estão localizadas
    caminho_diretorio = rf"{caminho_arquivos}"

    for imagem in os.listdir(caminho_diretorio):
        if imagem.endswith(".jpg"):
            caminho_completo = rf"{caminho_diretorio}\{imagem}"

            img = cv2.imread(caminho_completo)

            upscaled_img = sr.upsample(img)

            nome_imagem = str(imagem).replace(".jpg", "")

            # Redimensionar para 1920x1080
            final_img = cv2.resize(upscaled_img, (1920, 1080), interpolation=cv2.INTER_CUBIC)
            cv2.imwrite(rf"""{caminho_diretorio}\{nome_imagem}_redimensionada.jpg""", final_img)

            print("Super-resolução concluída!")

        elif imagem.endswith(".png"):
            caminho_completo = rf"{caminho_diretorio}\{imagem}"

            img = cv2.imread(caminho_completo)

            upscaled_img = sr.upsample(img)

            nome_imagem = str(imagem).replace(".png", "")

            # Redimensionar para 1920x1080
            final_img = cv2.resize(upscaled_img, (1920, 1080), interpolation=cv2.INTER_CUBIC)
            cv2.imwrite(rf"""{caminho_diretorio}\{nome_imagem}_redimensionada.png""", final_img)

            print("Super-resolução concluída!")


if __name__ == "__main__":
    redimensionar_imagem(caminho_arquivos=rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Diario do Dinheiro\1. 5 Erros Comuns que os Investidores Iniciantes Devem Evitar\Video")