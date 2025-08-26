# Psico - Servidor IA Conversacional

## 📞 Visão Geral

Sistema de servidor Python que conecta com telefone (+55 11 982149143) e oferece uma IA conversacional como "ombro amigo" para apoio emocional e conversas terapêuticas.

## 🎯 Objetivos

- **Conectividade Telefônica**: Receber chamadas no número especificado
- **IA Conversacional**: Fornecer conversas naturais e empáticas
- **Contexto Terapêutico**: Apoio emocional como "ombro amigo"
- **Sistema Robusto**: Servidor escalável e confiável

## 🏗️ Arquitetura

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Telefone      │───▶│  Servidor       │───▶│   IA            │
│ +55 11 982149143│    │   Python        │    │  Conversacional │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │
                              ▼
                       ┌─────────────────┐
                       │   Banco de      │
                       │   Dados         │
                       └─────────────────┘
```

## 🚀 Tecnologias

- **Backend**: Python (FastAPI/Flask)
- **IA**: OpenAI GPT ou similar
- **Telefonia**: Twilio/Plivo
- **Banco**: SQLite/PostgreSQL
- **Audio**: Speech-to-Text, Text-to-Speech

## 📁 Estrutura do Projeto

```
psico/
├── docs/                    # Documentação
├── src/                     # Código fonte
│   ├── server/             # Servidor principal
│   ├── ai/                 # Módulos de IA
│   ├── telephony/          # Integração telefônica
│   └── database/           # Camada de dados
├── config/                 # Configurações
├── tests/                  # Testes
├── requirements.txt        # Dependências Python
└── README.md              # Este arquivo
```

## 🛠️ Setup Inicial

1. **Clone o repositório**
2. **Instale dependências**: `pip install -r requirements.txt`
3. **Configure variáveis de ambiente**
4. **Execute o servidor**: `python src/server/main.py`

## 📚 Documentação

- [Especificação Técnica](./docs/technical-spec.md)
- [Guia de Desenvolvimento](./docs/development-guide.md)
- [API Reference](./docs/api-reference.md)
- [Deploy Guide](./docs/deploy-guide.md)

## 🔐 Configuração

Copie `.env.example` para `.env` e configure:

```env
# Telefonia
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
PHONE_NUMBER=+5511982149143

# IA
OPENAI_API_KEY=your_openai_key
AI_MODEL=gpt-4

# Servidor
PORT=8000
DEBUG=True
```

## 📞 Como Funciona

1. **Chamada Recebida**: Sistema detecta chamada no número
2. **Processamento de Áudio**: Converte fala em texto
3. **IA Conversacional**: Gera resposta contextual
4. **Síntese de Voz**: Converte resposta em áudio
5. **Retorno**: Envia áudio de volta para o telefone

## 🤝 Contribuição

Siga as diretrizes em [docs/development-guide.md](./docs/development-guide.md)

## 📄 Licença

MIT License - veja [LICENSE](LICENSE) para detalhes 

---

## 💰 Estimativa de Custos por Sessão (em Reais)

### Custo por Hora de Sessão (1 usuário)

| Serviço         | Custo por hora (R$) | Observação                        |
|-----------------|---------------------|-----------------------------------|
| Twilio Voz      | R$ 13,80            | 60 min x R$ 0,23/min              |
| OpenAI GPT-4    | R$ 4,20             | 60 min x R$ 0,07/min              |
| ElevenLabs TTS  | R$ 0,037            | 60 min x R$ 0,00062/min           |
| Infraestrutura  | R$ 0,47             | 60 min x R$ 0,0078/min            |
| **Total**       | **R$ 18,51**        |                                   |

### Explicação
- **Twilio**: Principal custo devido à telefonia no Brasil.
- **OpenAI**: Estimativa baseada em conversas naturais.
- **ElevenLabs**: Custo muito baixo por sessão.
- **Infraestrutura**: Servidor cloud incluso na estimativa.

### Exemplo de Cálculo
- **Sessão de 1 hora (1 usuário):** **R$ 18,51**
- **Sessão de 30 minutos:** R$ 9,26
- **Sessão de 10 minutos:** R$ 3,08

> Os valores são estimativas baseadas na cotação de R$ 5,20 por dólar e podem variar conforme volume, promoções e negociações com fornecedores. Consulte sempre os preços atualizados nos sites oficiais (Twilio, OpenAI, ElevenLabs, AWS/DigitalOcean). 