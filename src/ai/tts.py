import os
import hashlib
from typing import Optional
from elevenlabs import generate, save, set_api_key
import boto3

ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")
ELEVENLABS_VOICE_ID = os.getenv("ELEVENLABS_VOICE_ID", "EXAVITQu4vr4xnSDxMaL")  # Voz padrão

# Configuração S3 opcional
S3_BUCKET = os.getenv("S3_BUCKET")
S3_REGION = os.getenv("S3_REGION")
S3_ACCESS_KEY = os.getenv("S3_ACCESS_KEY")
S3_SECRET_KEY = os.getenv("S3_SECRET_KEY")

set_api_key(ELEVENLABS_API_KEY)

def _tts_cache_key(text: str, voice: str) -> str:
    """
    Gera um nome de arquivo único para o texto e voz, usando SHA-256.
    """
    h = hashlib.sha256(f"{voice}:{text}".encode("utf-8")).hexdigest()
    return f"tts_{voice}_{h}.mp3"

def generate_tts_audio(text: str, output_path: Optional[str] = None, voice_id: Optional[str] = None) -> str:
    """
    Gera áudio TTS usando ElevenLabs e salva em arquivo MP3.
    Usa cache local/S3 para evitar gerar o mesmo áudio repetidamente.
    Se S3 estiver configurado, faz upload e retorna a URL pública.
    Caso contrário, retorna o caminho local do arquivo MP3.
    Args:
        text: Texto a ser convertido em áudio.
        output_path: Caminho opcional para salvar o arquivo localmente (ignorado se usar cache).
        voice_id: ID da voz ElevenLabs (opcional).
    Returns:
        Caminho local do arquivo MP3 ou URL pública no S3.
    """
    voice = voice_id or ELEVENLABS_VOICE_ID
    cache_filename = _tts_cache_key(text, voice)
    audio_dir = os.path.join("static", "audio")
    os.makedirs(audio_dir, exist_ok=True)
    local_path = os.path.join(audio_dir, cache_filename)

    # Se S3 configurado, sempre retorna a URL S3 (e faz upload se necessário)
    if S3_BUCKET and S3_REGION and S3_ACCESS_KEY and S3_SECRET_KEY:
        s3 = boto3.client(
            "s3",
            region_name=S3_REGION,
            aws_access_key_id=S3_ACCESS_KEY,
            aws_secret_access_key=S3_SECRET_KEY
        )
        s3_key = cache_filename
        try:
            s3.head_object(Bucket=S3_BUCKET, Key=s3_key)
        except Exception:
            # Não existe no S3, gera e faz upload
            if not os.path.exists(local_path):
                audio = generate(
                    text=text,
                    voice=voice,
                    model="eleven_multilingual_v2"
                )
                save(audio, local_path)
            s3.upload_file(local_path, S3_BUCKET, s3_key, ExtraArgs={"ContentType": "audio/mpeg"})
        url = f"https://{S3_BUCKET}.s3.{S3_REGION}.amazonaws.com/{s3_key}"
        return url

    # Se não tem S3, usa local
    if not os.path.exists(local_path):
        audio = generate(
            text=text,
            voice=voice,
            model="eleven_multilingual_v2"
        )
        save(audio, local_path)
    return local_path 