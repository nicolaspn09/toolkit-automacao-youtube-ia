import json
import time
import requests
from pydantic import BaseModel, Field
from groq import Groq

# 1. Configurações
GROQ_API_KEY = 'REMOVED_FOR_GITHUB'
JSON2VIDEO_API_KEY = 'REMOVED_FOR_GITHUB'
client = Groq(api_key=GROQ_API_KEY)

# Use seus vídeos do "My Drive" aqui para evitar erros de 404
VIDEO_ASSETS = ["https://media.json2video.com/wi36ni9m06/files/Video_Project.mp4"]

class Scene(BaseModel):
    text_overlay: str = Field(description="Short, punchy text (max 5 words)")
    voiceover_script: str = Field(description="Script for True Crime Corporativo style")

class VideoScript(BaseModel):
    title: str
    scenes: list[Scene]
    cta: str = Field(description="Call to action for Nexus Automate and Jogo Anticrime")

def generate_video_content(topic):
    print(f"🧠 Gerando roteiro para: {topic}...")
    
    # Prompt ajustado para o seu nicho
    system_instruction = f"""
    You are an expert scriptwriter for a 'True Crime Corporativo' YouTube channel.
    Tone: Suspenseful, professional, informative.
    Style: Focus on human error, corporate failure, and data disasters.
    Schema: {VideoScript.model_json_schema()}
    """
    
    user_prompt = f"""
    Write a 3-scene documentary-style script about: '{topic}'.
    - Scene 1: The Hook/Disaster.
    - Scene 2: The Human/System Error behind it.
    - Scene 3: The devastating result.
    - CTA: Promote 'Nexus Automate' for consultancy and the 'Jogo Anticrime' simulator.
    """
    
    response = client.chat.completions.create(
        messages=[{"role": "system", "content": system_instruction},
                  {"role": "user", "content": user_prompt}],
        model="llama3-70b-8192", 
        response_format={"type": "json_object"}
    )
    return json.loads(response.choices[0].message.content)

def create_video_via_api(script_data, is_short=True):
    resolution = "1080x1920" if is_short else "full-hd"
    
    # Payload preparado para aceitar cenas + cta
    movie_payload = {"resolution": resolution, "quality": "high", "scenes": []}
    
    duration = 6 # Aumentado para dar tempo de absorver a história
    
    # 1. Cenas do roteiro
    for scene in script_data.get("scenes", []):
        movie_payload["scenes"].append({
            "elements": [
                {"type": "video", "src": VIDEO_ASSETS[0], "duration": duration},
                {"type": "text", "text": scene["text_overlay"], "duration": duration, 
                 "position": "center-center", "font-family": "Oswald", "font-size": "70px", 
                 "color": "#FFFFFF", "background-color": "#000000", "text-align": "center"}
            ]
        })
        
    # 2. Cena Final (CTA)
    movie_payload["scenes"].append({
        "elements": [
            {"type": "video", "src": VIDEO_ASSETS[0], "duration": 5},
            {"type": "text", "text": script_data.get("cta"), "duration": 5, 
             "position": "center-center", "font-family": "Oswald", "font-size": "50px", 
             "color": "#FFD700", "background-color": "#000000", "text-align": "center"}
        ]
    })
        
    headers = {"x-api-key": JSON2VIDEO_API_KEY, "Content-Type": "application/json"}
    response = requests.post("https://api.json2video.com/v2/movies", headers=headers, json=movie_payload)
    
    if response.status_code == 200:
        project_id = response.json().get('project')
        print(f"✅ Vídeo em renderização! ID: {project_id}")
        check_video_status(project_id)

def check_video_status(project_id):
    # (Manter sua função check_video_status aqui)
    pass

if __name__ == "__main__":
    # Exemplo de tema: "A falha do CrowdStrike" ou "O erro de digitação de 1 milhão"
    script = generate_video_content("A pane global causada por uma linha de código")
    create_video_via_api(script, is_short=True)