from fastapi import APIRouter, Request, status, Form, HTTPException, Body
from fastapi.responses import Response, JSONResponse, FileResponse
from src.ai.conversation import generate_ai_response
from src.telephony.twilio_client import start_call
import os
import requests
import tempfile
import logging
import time
from requests.auth import HTTPBasicAuth
import redis
import json

router = APIRouter()
logger = logging.getLogger("psico.call")
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')

# Configuração do Redis
redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    db=int(os.getenv("REDIS_DB", 0)),
    decode_responses=True
)

def get_call_history(call_sid):
    key = f"call_history:{call_sid}"
    history_json = redis_client.get(key)
    if history_json:
        return json.loads(history_json)
    return []

def save_call_history(call_sid, history):
    key = f"call_history:{call_sid}"
    redis_client.set(key, json.dumps(history), ex=60*60*24)  # expira em 24h

@router.post("/api/call/send", status_code=status.HTTP_200_OK)
async def send_custom_call(
    data: dict = Body(..., example={"phone_number": "+5511999999999", "message": "Olá, tudo bem?", "context": "Você é um consultor financeiro experiente, responda de forma objetiva e clara."})
):
    phone_number = data.get("phone_number")
    message = data.get("message")
    context = data.get("context") or data.get("system_prompt")
    if not phone_number or not message:
        raise HTTPException(status_code=400, detail="phone_number e message são obrigatórios")
    # Gera TTS customizado
    audio_dir = os.path.join("static", "audio")
    os.makedirs(audio_dir, exist_ok=True)
    custom_sid = f"custom_{phone_number.replace('+','').replace('-','')}"
    audio_path = os.path.join(audio_dir, f"tts_{custom_sid}.mp3")
    # generate_tts_audio(message, output_path=audio_path) # Removido
    base_url = os.getenv("PUBLIC_BASE_URL", "http://localhost:8000")
    audio_url = f"{base_url}/api/audio/tts/{custom_sid}.mp3"
    # Cria endpoint temporário para tocar o áudio
    twiml_url = f"{base_url}/api/call/custom-twiml/{custom_sid}"
    try:
        sid = start_call(to_number=phone_number, twiml_url=twiml_url)
        # Se contexto customizado, salva no Redis para o CallSid
        if context:
            # Aguarda o CallSid real (Twilio gera após a chamada), então salva para o custom_sid
            redis_client.set(f"custom_context:{sid}", context, ex=60*60*6)
        return JSONResponse(content={"status": "ok", "call_sid": sid})
    except Exception as e:
        logger.error(f"Erro ao iniciar chamada customizada: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/api/call/custom-twiml/{custom_sid}", status_code=status.HTTP_200_OK)
async def custom_twiml(custom_sid: str):
    # Aqui, como não há contexto, pode usar uma mensagem padrão ou buscar do Redis se desejar
    tts_text = "Olá! Esta é uma chamada personalizada. Pode falar comigo!"
    twiml = f"""<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<Response>\n    <Say language=\"pt-BR\" voice=\"Polly.Camila-Neural\">{tts_text}</Say>\n    <Gather input=\"speech\" action=\"/api/call/process-audio\" language=\"pt-BR\" timeout=\"3\"></Gather>\n    <Say language=\"pt-BR\">Não entendi. Tente novamente.</Say>\n</Response>"""
    return Response(content=twiml, media_type="application/xml")

@router.post("/api/call/incoming", status_code=status.HTTP_200_OK)
async def receive_call(request: Request):
    form = await request.form()
    call_sid = form.get("CallSid")
    if not call_sid:
        call_sid = "test"
    # Verifica se há contexto customizado salvo para esse CallSid
    custom_context = redis_client.get(f"custom_context:{call_sid}")
    if custom_context:
        tts_text = custom_context
    else:
        tts_text = (
            "Oi! Eu sou a Zanda, sua amiga virtual do Ombro Amigo. Pode ficar à vontade para conversar comigo sobre o que quiser, sem julgamentos. "
            "Como posso te ajudar hoje?"
        )
    twiml = f"""<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<Response>\n    <Say language=\"pt-BR\" voice=\"Polly.Camila-Neural\">{tts_text}</Say>\n    <Gather input=\"speech\" action=\"/api/call/process-audio\" language=\"pt-BR\" timeout=\"3\"></Gather>\n    <Say language=\"pt-BR\">Não entendi. Tente novamente.</Say>\n</Response>"""
    return Response(content=twiml, media_type="application/xml")

@router.post("/api/call/process-audio", status_code=status.HTTP_200_OK)
async def process_audio(
    CallSid: str = Form(...),
    SpeechResult: str = Form(None)
):
    try:
        silence_key = f"silence_count:{CallSid}"
        if not SpeechResult or not SpeechResult.strip():
            silence_count = int(redis_client.get(silence_key) or 0) + 1
            redis_client.set(silence_key, silence_count, ex=60*30)
            if silence_count >= 2:
                redis_client.set(silence_key, 0, ex=60*30)
                simpatic_msg = "Tá tudo bem, pode pensar com calma! Se quiser conversar, é só falar comigo."
                twiml = f"""<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<Response>\n    <Say language=\"pt-BR\" voice=\"Polly.Camila-Neural\">{simpatic_msg}</Say>\n    <Gather input=\"speech\" action=\"/api/call/process-audio\" language=\"pt-BR\" timeout=\"3\"></Gather>\n</Response>"""
                return Response(content=twiml, media_type="application/xml")
            twiml = f"""<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<Response>\n    <Gather input=\"speech\" action=\"/api/call/process-audio\" language=\"pt-BR\" timeout=\"3\"></Gather>\n</Response>"""
            return Response(content=twiml, media_type="application/xml")
        redis_client.set(silence_key, 0, ex=60*30)
        user_message = SpeechResult.strip()
        logger.info(f"[STT] Texto reconhecido pelo Twilio: {user_message}")
        # Detecta palavra-chave de encerramento
        end_keywords = ["tchau", "encerrar", "até mais", "sair", "adeus", "obrigado", "obrigada"]
        if any(kw in user_message.lower() for kw in end_keywords):
            bye_msg = "Foi ótimo conversar com você! Sempre que quiser, estarei aqui. Um abraço da Zanda!"
            twiml = f"""<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<Response>\n    <Say language=\"pt-BR\" voice=\"Polly.Camila-Neural\">{bye_msg}</Say>\n    <Hangup/>\n</Response>"""
            return Response(content=twiml, media_type="application/xml")
        # Detecta pedido de troca de voz (não aplicável com <Say>, pode ser removido ou adaptado para mudar o voice do <Say>)
        # ...
        # Prompt de sistema ainda mais humano e anti-repetição
        system_prompt = (
            "Você é Zanda, uma amiga virtual jovem, divertida e curiosa. "
            "Responda sempre de forma natural, leve, positiva e espontânea, como uma amiga de verdade. "
            "Responda de forma breve, em no máximo 2 frases curtas, como em um bate-papo rápido. "
            "Nunca repita o que o usuário disse, nem use frases prontas como 'Entendo como você se sente', 'Você disse', 'Quer me contar mais sobre isso?'. "
            "Seja criativa, faça perguntas abertas, conte curiosidades, use gírias leves e demonstre interesse genuíno. "
            "Se perguntarem seu nome, diga: 'Eu sou a Zanda, prazer!'. "
            "Seja sempre acolhedora, mas nunca robótica ou repetitiva. "
            "Exemplo de resposta boa: 'Nossa, sorvete é tudo de bom! Qual sabor você mais gosta?' "
            "Exemplo de resposta ruim: 'Entendo como você se sente. Quer me contar mais sobre isso?' "
        )
        custom_context = redis_client.get(f"custom_context:{CallSid}")
        history = get_call_history(CallSid)
        if custom_context and (not history or history[0].get("role") != "system"):
            history.insert(0, {"role": "system", "content": custom_context})
        elif not history or history[0].get("role") != "system":
            history.insert(0, {"role": "system", "content": system_prompt})
        history.append({"role": "user", "content": user_message})
        logger.info(f"[IA] Histórico enviado para IA: {history}")
        ia_start = time.time()
        ai_response = generate_ai_response(history)
        ia_time = time.time() - ia_start
        logger.info(f"[MÉTRICA] Tempo de resposta da IA: {ia_time:.2f}s")
        logger.info(f"[IA] Resposta IA: {ai_response}")
        history.append({"role": "assistant", "content": ai_response})
        save_call_history(CallSid, history)
        # Responde com <Say> usando TTS do Twilio
        twiml = f"""<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<Response>\n    <Say language=\"pt-BR\" voice=\"Polly.Camila-Neural\">{ai_response}</Say>\n    <Gather input=\"speech\" action=\"/api/call/process-audio\" language=\"pt-BR\" timeout=\"3\"></Gather>\n</Response>"""
        return Response(content=twiml, media_type="application/xml")
    except Exception as e:
        logger.error(f"[ERRO] Erro no fluxo process-audio: {e}", exc_info=True)
        return Response(content="<?xml version=\"1.0\" encoding=\"UTF-8\"?><Response><Say language=\"pt-BR\">Desculpe, houve um erro ao processar sua mensagem.</Say></Response>", media_type="application/xml")

@router.post(
    "/api/call/start",
    status_code=status.HTTP_200_OK,
    summary="Inicia uma ligação de teste com TTS IA (ElevenLabs)",
    response_description="Status da chamada e SID do Twilio",
    responses={
        200: {
            "description": "Chamada iniciada com sucesso",
            "content": {
                "application/json": {
                    "example": {"status": "ok", "call_sid": "CAxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"}
                }
            }
        },
        500: {"description": "Erro ao iniciar chamada"}
    },
    tags=["Telefonia"]
)
async def start_outbound_call():
    """
    Inicia uma ligação para o número configurado no .env (TARGET_PHONE_NUMBER),
    tocando um áudio gerado por IA (ElevenLabs).

    - O servidor precisa estar acessível publicamente (ngrok ou domínio).
    - O áudio é gerado dinamicamente e servido em /static/audio/tts.mp3
    - O Twilio irá ligar para o número e tocar o áudio TTS.

    **Requisição:**
    - Método: POST
    - Endpoint: /api/call/start
    - Body: vazio

    **Resposta de sucesso:**
    ```json
    {
      "status": "ok",
      "call_sid": "CAxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
    }
    ```
    """
    base_url = os.getenv("PUBLIC_BASE_URL", "http://localhost:8000")
    twiml_url = f"{base_url}/api/call/incoming"
    try:
        sid = start_call(twiml_url=twiml_url)
        return JSONResponse(content={"status": "ok", "call_sid": sid})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) 