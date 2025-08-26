# CallBot - Sistema de IA Conversacional para Telefonia

## 📞 Visão Geral

CallBot é um sistema avançado de servidor Python que oferece uma IA conversacional através de chamadas telefônicas, funcionando como um "ombro amigo" para apoio emocional e conversas terapêuticas. O sistema integra tecnologias de ponta em telefonia, inteligência artificial e processamento de áudio.

## 🎯 Objetivos

- **🤖 IA Conversacional Avançada**: Conversas naturais e empáticas usando GPT-4
- **📞 Conectividade Telefônica**: Integração completa com Twilio para receber chamadas
- **🎵 Processamento de Áudio**: Speech-to-Text e Text-to-Speech de alta qualidade
- **💬 Contexto Terapêutico**: Apoio emocional como "ombro amigo"
- **⚡ Sistema Robusto**: Arquitetura escalável e confiável
- **🔒 Segurança**: Proteção de dados e privacidade

## 🏗️ Arquitetura

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Telefone      │───▶│  CallBot        │───▶│   OpenAI GPT-4  │
│   (Twilio)      │    │   Server        │    │   Conversacional │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │
                              ▼
                       ┌─────────────────┐
                       │   PostgreSQL    │
                       │   + Redis       │
                       └─────────────────┘
```

## 🚀 Tecnologias

### Backend & IA
- **Python 3.9+** com FastAPI
- **OpenAI GPT-4** para conversas inteligentes
- **ElevenLabs** para síntese de voz natural
- **Redis** para cache e sessões

### Telefonia & Infraestrutura
- **Twilio** para integração telefônica
- **PostgreSQL** para persistência de dados
- **Docker** para containerização
- **AWS S3** para armazenamento de áudio

### Monitoramento & Segurança
- **Sentry** para monitoramento de erros
- **Prometheus** para métricas
- **Rate Limiting** para proteção
- **CORS** configurado

## 📁 Estrutura do Projeto

```
callbot/
├── 📚 docs/                    # Documentação completa
│   ├── api-reference.md       # Referência da API
│   ├── development-guide.md   # Guia de desenvolvimento
│   ├── deploy-guide.md        # Guia de deploy
│   ├── technical-spec.md      # Especificação técnica
│   └── roadmap.md             # Roadmap do projeto
├── 🐍 src/                     # Código fonte
│   ├── server/                # Servidor principal
│   │   ├── app.py            # Aplicação FastAPI
│   │   ├── main.py           # Entry point
│   │   ├── middleware/       # Middlewares
│   │   └── routes/           # Rotas da API
│   ├── ai/                   # Módulos de IA
│   │   ├── conversation.py   # Lógica de conversação
│   │   └── tts.py           # Text-to-Speech
│   ├── telephony/            # Integração telefônica
│   │   └── twilio_client.py  # Cliente Twilio
│   └── database/             # Camada de dados
├── 🐳 docker/                 # Configurações Docker
│   └── Dockerfile.prod       # Dockerfile produção
├── 📄 requirements.txt        # Dependências Python
├── 📄 requirements-dev.txt    # Dependências desenvolvimento
├── 🐳 docker-compose.yml      # Orquestração Docker
├── 📋 env.example            # Exemplo de configuração
└── 📖 README.md              # Este arquivo
```

## 🛠️ Setup Rápido

### Pré-requisitos
- Python 3.9+
- Docker e Docker Compose
- Conta Twilio (gratuita)
- Chave API OpenAI
- Chave API ElevenLabs

### Instalação

1. **Clone o repositório**
```bash
git clone https://github.com/andreabreu/callbot.git
cd callbot
```

2. **Configure as variáveis de ambiente**
```bash
cp env.example .env
# Edite o arquivo .env com suas credenciais
```

3. **Execute com Docker (recomendado)**
```bash
docker-compose up -d
```

4. **Ou execute localmente**
```bash
pip install -r requirements.txt
python src/server/main.py
```

## 🔐 Configuração

Copie `env.example` para `.env` e configure:

```env
# ===== CONFIGURAÇÕES DO SERVIDOR =====
DEBUG=True
PORT=8000
HOST=0.0.0.0
SECRET_KEY=your-secret-key-change-this-in-production

# ===== BANCO DE DADOS =====
DATABASE_URL=postgresql://psico:password@localhost/psico_prod

# ===== TWILIO =====
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=+5511999999999

# ===== OPENAI =====
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4

# ===== ELEVENLABS (TTS AVANÇADO) =====
ELEVENLABS_API_KEY=your_elevenlabs_api_key
ELEVENLABS_VOICE_ID=voice_id_here

# ===== AWS S3 (ARMAZENAMENTO DE ÁUDIO) =====
S3_BUCKET=your_s3_bucket_name
S3_REGION=us-east-2
S3_ACCESS_KEY=your_aws_access_key
S3_SECRET_KEY=your_aws_secret_key
```

## 📞 Como Funciona

### Fluxo de uma Chamada

1. **📞 Chamada Recebida**: Sistema detecta chamada via webhook Twilio
2. **🎤 Processamento de Áudio**: Converte fala em texto usando STT
3. **🧠 IA Conversacional**: GPT-4 gera resposta contextual e empática
4. **🎵 Síntese de Voz**: ElevenLabs converte resposta em áudio natural
5. **📤 Retorno**: Envia áudio de volta para o telefone
6. **💾 Persistência**: Salva contexto da conversa no banco

### Características da IA

- **Personalidade**: "Ombro amigo" - empático e acolhedor
- **Contexto**: Mantém memória da conversa
- **Detecção de Emergência**: Identifica situações críticas
- **Adaptação**: Ajusta tom e estilo conforme o usuário

## 📚 Documentação

- [📋 Especificação Técnica](./docs/technical-spec.md) - Arquitetura detalhada
- [🛠️ Guia de Desenvolvimento](./docs/development-guide.md) - Como contribuir
- [🔌 API Reference](./docs/api-reference.md) - Endpoints disponíveis
- [🚀 Deploy Guide](./docs/deploy-guide.md) - Como fazer deploy
- [🗺️ Roadmap](./docs/roadmap.md) - Próximas funcionalidades

## 💰 Estimativa de Custos

### Custo por Hora de Sessão (1 usuário)

| Serviço         | Custo por hora (R$) | Observação                        |
|-----------------|---------------------|-----------------------------------|
| Twilio Voz      | R$ 13,80            | 60 min x R$ 0,23/min              |
| OpenAI GPT-4    | R$ 4,20             | 60 min x R$ 0,07/min              |
| ElevenLabs TTS  | R$ 0,037            | 60 min x R$ 0,00062/min           |
| Infraestrutura  | R$ 0,47             | 60 min x R$ 0,0078/min            |
| **Total**       | **R$ 18,51**        |                                   |

### Exemplos de Custo
- **Sessão de 1 hora:** R$ 18,51
- **Sessão de 30 minutos:** R$ 9,26
- **Sessão de 10 minutos:** R$ 3,08

> 💡 **Dica**: Os valores são estimativas baseadas na cotação de R$ 5,20 por dólar. Consulte sempre os preços atualizados nos sites oficiais.

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

### Diretrizes de Contribuição
- Siga o padrão de código existente
- Adicione testes para novas funcionalidades
- Atualize a documentação quando necessário
- Verifique se todos os testes passam

## 🐛 Reportando Bugs

Use o [GitHub Issues](https://github.com/andreabreu/callbot/issues) para reportar bugs ou solicitar novas funcionalidades.

## 📄 Licença

Este projeto está licenciado sob a MIT License - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 🙏 Agradecimentos

- [OpenAI](https://openai.com/) pela API GPT-4
- [Twilio](https://twilio.com/) pela integração telefônica
- [ElevenLabs](https://elevenlabs.io/) pela síntese de voz
- [FastAPI](https://fastapi.tiangolo.com/) pelo framework web

---

## 📞 Suporte

- 📧 Email: andre.abreu@live.com
- 🐛 Issues: [GitHub Issues](https://github.com/andreabreu/callbot/issues)
- 📖 Docs: [Documentação](./docs/)

**⭐ Se este projeto te ajudou, considere dar uma estrela no repositório!** 