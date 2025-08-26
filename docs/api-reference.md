# 📚 Referência da API - Psico IA Conversacional

## 🌐 Base URL

```
Desenvolvimento: http://localhost:8000
Produção: https://api.psico.com.br
```

## 🔐 Autenticação

### JWT Token
```http
Authorization: Bearer <token>
```

### Obter Token
```http
POST /auth/login
Content-Type: application/json

{
  "username": "admin",
  "password": "password"
}
```

## 📞 Endpoints de Chamadas

### Receber Chamada
```http
POST /api/call/incoming
Content-Type: application/x-www-form-urlencoded

{
  "CallSid": "CA1234567890",
  "From": "+5511999999999",
  "To": "+5511999999999",
  "CallStatus": "ringing"
}
```

**Resposta:**
```xml
<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Say language="pt-BR">Olá! Sou seu ombro amigo virtual. Como você está se sentindo hoje?</Say>
    <Record action="/api/call/process-audio" maxLength="30" />
</Response>
```

### Processar Áudio
```http
POST /api/call/process-audio
Content-Type: application/x-www-form-urlencoded

{
  "CallSid": "CA1234567890",
  "RecordingUrl": "https://api.twilio.com/2010-04-01/Accounts/AC123/Recordings/RE123",
  "RecordingDuration": "15"
}
```

**Resposta:**
```xml
<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Say language="pt-BR">Entendo como você se sente. Vamos conversar sobre isso.</Say>
    <Record action="/api/call/process-audio" maxLength="30" />
</Response>
```

### Status da Chamada
```http
POST /api/call/status
Content-Type: application/x-www-form-urlencoded

{
  "CallSid": "CA1234567890",
  "CallStatus": "completed"
}
```

## 💬 Endpoints de Conversação

### Iniciar Conversa
```http
POST /api/conversation/start
Content-Type: application/json

{
  "phone_number": "+5511999999999",
  "personality": "ombro_amigo"
}
```

**Resposta:**
```json
{
  "conversation_id": "conv_1234567890",
  "status": "active",
  "message": "Conversa iniciada com sucesso",
  "ai_response": "Olá! Sou seu ombro amigo virtual. Como você está se sentindo hoje?"
}
```

### Processar Mensagem
```http
POST /api/conversation/{conversation_id}/message
Content-Type: application/json

{
  "message": "Estou me sentindo um pouco triste hoje",
  "audio_url": "https://example.com/audio.mp3"
}
```

**Resposta:**
```json
{
  "message_id": "msg_1234567890",
  "ai_response": "Entendo que você está se sentindo triste. É normal ter dias assim. Quer me contar mais sobre o que está acontecendo?",
  "sentiment_score": -0.3,
  "processing_time": 1.2
}
```

### Obter Histórico
```http
GET /api/conversation/{conversation_id}/history
Authorization: Bearer <token>
```

**Resposta:**
```json
{
  "conversation_id": "conv_1234567890",
  "messages": [
    {
      "id": "msg_1",
      "role": "user",
      "content": "Estou me sentindo triste",
      "timestamp": "2024-01-15T10:30:00Z",
      "sentiment_score": -0.3
    },
    {
      "id": "msg_2", 
      "role": "assistant",
      "content": "Entendo como você se sente...",
      "timestamp": "2024-01-15T10:30:01Z"
    }
  ],
  "total_messages": 2
}
```

### Encerrar Conversa
```http
POST /api/conversation/{conversation_id}/end
Content-Type: application/json

{
  "reason": "user_requested"
}
```

**Resposta:**
```json
{
  "conversation_id": "conv_1234567890",
  "status": "ended",
  "duration_minutes": 15,
  "total_messages": 20,
  "final_message": "Obrigado por conversar comigo. Lembre-se que estou sempre aqui quando precisar."
}
```

## 🎭 Endpoints de Personalidade

### Listar Personalidades
```http
GET /api/personality/list
Authorization: Bearer <token>
```

**Resposta:**
```json
{
  "personalities": [
    {
      "id": "ombro_amigo",
      "name": "Ombro Amigo",
      "description": "Apoio emocional e conversas terapêuticas",
      "characteristics": ["empático", "não-julgador", "apoiador"]
    },
    {
      "id": "mentor",
      "name": "Mentor",
      "description": "Orientação e conselhos práticos",
      "characteristics": ["orientador", "prático", "motivador"]
    }
  ]
}
```

### Configurar Personalidade
```http
POST /api/conversation/{conversation_id}/personality
Content-Type: application/json

{
  "personality_id": "ombro_amigo",
  "custom_settings": {
    "tone": "caloroso",
    "response_length": "medium"
  }
}
```

## 📊 Endpoints de Analytics

### Estatísticas da Conversa
```http
GET /api/analytics/conversation/{conversation_id}
Authorization: Bearer <token>
```

**Resposta:**
```json
{
  "conversation_id": "conv_1234567890",
  "metrics": {
    "duration_minutes": 15,
    "total_messages": 20,
    "user_messages": 10,
    "ai_messages": 10,
    "average_sentiment": 0.2,
    "sentiment_trend": "improving",
    "topics_discussed": ["tristeza", "família", "trabalho"]
  }
}
```

### Relatório de Usuário
```http
GET /api/analytics/user/{phone_number}
Authorization: Bearer <token>
```

**Resposta:**
```json
{
  "phone_number": "+5511999999999",
  "total_conversations": 5,
  "total_duration_hours": 2.5,
  "average_sentiment": 0.1,
  "frequent_topics": ["trabalho", "relacionamentos", "saúde"],
  "conversation_history": [
    {
      "date": "2024-01-15",
      "duration_minutes": 30,
      "sentiment": 0.3
    }
  ]
}
```

## 🔧 Endpoints de Configuração

### Configurações do Sistema
```http
GET /api/config/system
Authorization: Bearer <token>
```

**Resposta:**
```json
{
  "ai_model": "gpt-4",
  "max_conversation_length": 60,
  "default_personality": "ombro_amigo",
  "audio_quality": "high",
  "response_timeout": 10
}
```

### Atualizar Configurações
```http
PUT /api/config/system
Content-Type: application/json
Authorization: Bearer <token>

{
  "ai_model": "gpt-4-turbo",
  "max_conversation_length": 90
}
```

## 🏥 Endpoints de Saúde

### Health Check
```http
GET /health
```

**Resposta:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:00Z",
  "services": {
    "database": "connected",
    "openai": "connected", 
    "twilio": "connected",
    "redis": "connected"
  }
}
```

### Status Detalhado
```http
GET /health/detailed
Authorization: Bearer <token>
```

**Resposta:**
```json
{
  "status": "healthy",
  "uptime_seconds": 86400,
  "memory_usage_mb": 512,
  "cpu_usage_percent": 15,
  "active_conversations": 3,
  "api_requests_per_minute": 25,
  "error_rate": 0.01
}
```

## 🚨 Endpoints de Emergência

### Detectar Crise
```http
POST /api/emergency/detect
Content-Type: application/json

{
  "conversation_id": "conv_1234567890",
  "message": "Não aguento mais viver",
  "sentiment_score": -0.9
}
```

**Resposta:**
```json
{
  "crisis_detected": true,
  "risk_level": "high",
  "recommended_action": "contact_emergency_services",
  "emergency_message": "Detectamos que você pode estar em crise. Por favor, ligue para o CVV: 188"
}
```

### Contatar Serviços de Emergência
```http
POST /api/emergency/contact
Content-Type: application/json
Authorization: Bearer <token>

{
  "conversation_id": "conv_1234567890",
  "phone_number": "+5511999999999",
  "risk_level": "high"
}
```

## 📝 Códigos de Status HTTP

| Código | Descrição |
|--------|-----------|
| 200 | Sucesso |
| 201 | Criado |
| 400 | Requisição inválida |
| 401 | Não autorizado |
| 403 | Proibido |
| 404 | Não encontrado |
| 422 | Dados inválidos |
| 500 | Erro interno do servidor |

## 🔄 Webhooks

### Configurar Webhook
```http
POST /api/webhooks/configure
Content-Type: application/json
Authorization: Bearer <token>

{
  "url": "https://your-app.com/webhook",
  "events": ["call.started", "call.ended", "message.processed"],
  "secret": "webhook_secret"
}
```

### Receber Webhook
```http
POST /webhook
Content-Type: application/json
X-Webhook-Signature: <signature>

{
  "event": "call.started",
  "data": {
    "conversation_id": "conv_1234567890",
    "phone_number": "+5511999999999",
    "timestamp": "2024-01-15T10:30:00Z"
  }
}
```

## 📋 Exemplos de Uso

### Fluxo Completo de Chamada

1. **Chamada recebida** → `/api/call/incoming`
2. **Processar áudio** → `/api/call/process-audio`
3. **Gerar resposta** → `/api/conversation/{id}/message`
4. **Retornar áudio** → TwiML com `<Say>` ou `<Play>`

### Exemplo com cURL

```bash
# Iniciar conversa
curl -X POST "http://localhost:8000/api/conversation/start" \
  -H "Content-Type: application/json" \
  -d '{
    "phone_number": "+5511999999999",
    "personality": "ombro_amigo"
  }'

# Processar mensagem
curl -X POST "http://localhost:8000/api/conversation/conv_123/message" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Estou me sentindo triste",
    "audio_url": "https://example.com/audio.mp3"
  }'
```

### Exemplo com Python

```python
import requests

# Configurar cliente
base_url = "http://localhost:8000"
headers = {"Authorization": "Bearer your_token"}

# Iniciar conversa
response = requests.post(
    f"{base_url}/api/conversation/start",
    json={
        "phone_number": "+5511999999999",
        "personality": "ombro_amigo"
    },
    headers=headers
)

conversation_id = response.json()["conversation_id"]

# Enviar mensagem
response = requests.post(
    f"{base_url}/api/conversation/{conversation_id}/message",
    json={"message": "Estou me sentindo triste"},
    headers=headers
)

ai_response = response.json()["ai_response"]
print(f"IA respondeu: {ai_response}")
``` 

---

## 🧪 Como Testar Chamada Real com TTS ElevenLabs

### 1. Configure as variáveis de ambiente

No seu arquivo `.env`:

```env
TWILIO_ACCOUNT_SID=seu_account_sid
twilio_AUTH_TOKEN=seu_auth_token
TWILIO_PHONE_NUMBER=+5511XXXXXXXX
TARGET_PHONE_NUMBER=+5511XXXXXXXX
ELEVENLABS_API_KEY=sua_api_key_elevenlabs
ELEVENLABS_VOICE_ID=EXAVITQu4vr4xnSDxMaL  # (ou outra voz de sua preferência)
PUBLIC_BASE_URL=https://<seu-endereco-ngrok-ou-dominio>
```

### 2. Inicie o servidor FastAPI

```bash
python src/server/main.py
```

### 3. Exponha seu servidor local com ngrok (ou use domínio público)

```bash
ngrok http 8000
```

Copie a URL HTTPS gerada pelo ngrok e coloque em `PUBLIC_BASE_URL` no seu `.env`.

### 4. Faça a requisição para iniciar a chamada

```bash
curl -X POST https://<seu-endereco-ngrok-ou-dominio>/api/call/start
```

Se tudo estiver correto, o Twilio irá ligar para o número configurado e tocará um áudio gerado pela IA com ElevenLabs.

### 5. Dicas de Debug
- Veja os logs do servidor para mensagens de erro.
- Verifique se o arquivo `static/audio/tts.mp3` está sendo gerado.
- Certifique-se de que o número do Twilio está habilitado para ligações para o Brasil.
- O endpoint `/api/call/incoming` precisa ser acessível publicamente para o Twilio.

### 6. Exemplo de resposta esperada

Ao receber a ligação, você ouvirá:

> "Olá! Esta mensagem foi gerada por IA com ElevenLabs. Seja bem-vindo ao ombro amigo virtual."

--- 