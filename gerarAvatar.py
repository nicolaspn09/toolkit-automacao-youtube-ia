from diffusers import StableDiffusionPipeline
import torch

def gerar_avatar(prompt, caminho_saida):
    modelo_id = "CompVis/stable-diffusion-v1-4"
    dispositivo = "cuda" if torch.cuda.is_available() else "cpu"
    pipeline = StableDiffusionPipeline.from_pretrained(modelo_id, torch_dtype=torch.float16 if dispositivo == "cuda" else torch.float32)
    pipeline.to(dispositivo)

    imagem = pipeline(prompt).images[0]
    imagem.save(caminho_saida)

# Gerar um avatar com o prompt desejado
gerar_avatar("Crie foto frontal de um avatar masculino com cabelo curto e expressão amigável", rf"C:\Users\nicol\OneDrive\Cursos online\Youtube\Segredos e Sombras\Automação\Avatar.png")