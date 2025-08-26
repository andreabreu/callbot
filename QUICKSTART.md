# 🚀 Quick Start - Psico IA Conversacional

## ⚡ Início Rápido (5 minutos)

Este guia te ajudará a configurar e executar o projeto Psico em menos de 5 minutos.

## 📋 Pré-requisitos

- **Docker** e **Docker Compose** instalados
- **Git** instalado
- Conta no **Twilio** (gratuita)
- API Key do **OpenAI**

## 🛠️ Setup Rápido

### 1. Clone e Configure

```bash
# Clone o repositório
git clone <repository-url>
cd psico

# Copie o arquivo de configuração
cp env.example .env

# Edite as variáveis de ambiente
nano .env
```

### 2. Configure as APIs

Edite o arquivo `.env` com suas credenciais:

```env
# Twilio (obtenha em https://console.twilio.com/)
TWILIO_ACCOUNT_SID=AC1234567890abcdef
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+5511999999999
TARGET_PHONE_NUMBER=+5511982149143

# OpenAI (obtenha em https://platform.openai.com/)
OPENAI_API_KEY=sk-1234567890abcdef
```

### 3. Execute com Docker

```bash
# Build e execute
docker-compose up --build

# Em outro terminal, verifique se está funcionando
curl http://localhost:8000/health
```

### 4. Configure Twilio Webhook

1. Acesse [Twilio Console](https://console.twilio.com/)
2. Vá em **Phone Numbers** → **Manage** → **Active numbers**
3. Clique no seu número
4. Configure o webhook:
   - **Voice Configuration** → **Webhook**
   - URL: `https://your-domain.com/api/call/incoming`
   - HTTP Method: `POST`

## 🧪 Teste Rápido

### Teste Local

```bash
# Teste o endpoint de chamada
curl -X POST http://localhost:8000/api/call/incoming \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "CallSid=test&From=+5511982149143&To=+5511999999999"
```

### Teste Real

1. Ligue para o número configurado no Twilio
2. O sistema deve responder com uma mensagem de boas-vindas
3. Fale algo e aguarde a resposta da IA

## 📁 Estrutura do Projeto

```
psico/
├── docs/                    # Documentação completa
├── src/                     # Código fonte
│   ├── server/             # Servidor FastAPI
│   ├── ai/                 # Módulos de IA
│   ├── telephony/          # Integração telefônica
│   └── database/           # Camada de dados
├── docker-compose.yml      # Orquestração Docker
├── requirements.txt        # Dependências Python
└── README.md              # Documentação principal
```

## 🔧 Comandos Úteis

```bash
# Ver logs em tempo real
docker-compose logs -f app

# Reiniciar apenas a aplicação
docker-compose restart app

# Executar testes
docker-compose exec app pytest

# Acessar o banco de dados
docker-compose exec postgres psql -U psico -d psico_dev

# Parar todos os serviços
docker-compose down
```

## 🌐 Acessos

- **API**: http://localhost:8000
- **Documentação**: http://localhost:8000/docs
- **Grafana**: http://localhost:3000 (admin/admin)
- **Prometheus**: http://localhost:9090

## 🚨 Troubleshooting

### Problema: "Port already in use"
```bash
# Verifique se há outros serviços usando as portas
lsof -i :8000
lsof -i :5432
lsof -i :6379

# Pare os serviços conflitantes ou mude as portas no docker-compose.yml
```

### Problema: "Twilio credentials invalid"
```bash
# Verifique suas credenciais
docker-compose exec app python -c "
import os
print('TWILIO_SID:', os.getenv('TWILIO_ACCOUNT_SID')[:10] + '...')
print('TWILIO_TOKEN:', '***' if os.getenv('TWILIO_AUTH_TOKEN') else 'NOT SET')
"
```

### Problema: "OpenAI API error"
```bash
# Teste a API key
docker-compose exec app python -c "
import openai
openai.api_key = 'your_key_here'
try:
    response = openai.ChatCompletion.create(
        model='gpt-3.5-turbo',
        messages=[{'role': 'user', 'content': 'Hello'}]
    )
    print('API OK:', response.choices[0].message.content)
except Exception as e:
    print('API Error:', e)
"
```

## 📚 Próximos Passos

1. **Leia a documentação completa** em `docs/`
2. **Configure um domínio** para produção
3. **Implemente SSL/TLS** com Let's Encrypt
4. **Configure monitoramento** com Prometheus/Grafana
5. **Implemente backup** automático do banco

## 🆘 Suporte

- **Documentação**: `docs/`
- **Issues**: GitHub Issues
- **Discussions**: GitHub Discussions
- **Wiki**: GitHub Wiki

## 🎯 Objetivos do Sistema

- ✅ **Recepção de chamadas** no número +55 11 982149143
- ✅ **IA conversacional** como "ombro amigo"
- ✅ **Processamento de áudio** (STT/TTS)
- ✅ **Gestão de contexto** das conversas
- ✅ **Detecção de emergência** e crise
- ✅ **Analytics** e monitoramento

---

**🎉 Parabéns! Seu servidor Psico está funcionando!**

Agora você pode começar a desenvolver e personalizar o sistema conforme suas necessidades. 