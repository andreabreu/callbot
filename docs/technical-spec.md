# 📋 Especificação Técnica - Psico IA Conversacional

## 🎯 Objetivos do Sistema

### Funcionalidades Principais
1. **Recepção de Chamadas**: Capturar chamadas no número +55 11 982149143
2. **Processamento de Áudio**: Converter fala em texto (Speech-to-Text)
3. **IA Conversacional**: Gerar respostas contextuais e empáticas
4. **Síntese de Voz**: Converter texto em áudio natural (Text-to-Speech)
5. **Gestão de Conversas**: Manter contexto e histórico das interações

### Requisitos Não-Funcionais
- **Disponibilidade**: 99.9% uptime
- **Latência**: < 2 segundos para resposta
- **Escalabilidade**: Suportar múltiplas chamadas simultâneas
- **Segurança**: Criptografia de dados e autenticação
- **Logs**: Monitoramento completo das interações

## 🏗️ Arquitetura Detalhada

### Componentes do Sistema

#### 1. **Servidor Principal** (`src/server/`)
```
├── main.py              # Ponto de entrada da aplicação
├── app.py               # Configuração FastAPI
├── routes/              # Endpoints da API
│   ├── call.py          # Endpoints de chamadas
│   ├── conversation.py  # Gestão de conversas
│   └── health.py        # Health checks
└── middleware/          # Middlewares (auth, logging, etc.)
```

#### 2. **Módulo de IA** (`src/ai/`)
```
├── conversation.py      # Lógica de conversação
├── context_manager.py   # Gestão de contexto
├── personality.py       # Personalidade "ombro amigo"
├── prompts.py          # Templates de prompts
└── models.py           # Modelos de dados da IA
```

#### 3. **Módulo de Telefonia** (`src/telephony/`)
```
├── twilio_client.py     # Cliente Twilio
├── call_handler.py      # Processamento de chamadas
├── audio_processor.py   # Processamento de áudio
└── voice_synthesizer.py # Síntese de voz
```

#### 4. **Camada de Dados** (`src/database/`)
```
├── models.py           # Modelos SQLAlchemy
├── repositories.py     # Repositórios de dados
├── migrations/         # Migrações do banco
└── connection.py       # Configuração de conexão
```

## 🔧 Stack Tecnológica

### Backend
- **Framework**: FastAPI (performance e async)
- **ORM**: SQLAlchemy 2.0
- **Banco**: PostgreSQL (produção) / SQLite (desenvolvimento)
- **Cache**: Redis (para sessões e contexto)

### IA e Processamento
- **IA Principal**: OpenAI GPT-4
- **Fallback**: GPT-3.5-turbo
- **STT**: OpenAI Whisper
- **TTS**: ElevenLabs ou OpenAI TTS
- **Embeddings**: OpenAI text-embedding-ada-002

### Telefonia
- **Provedor**: Twilio
- **Webhooks**: Para receber chamadas
- **TwiML**: Para controle de chamadas

### Infraestrutura
- **Containerização**: Docker
- **Orquestração**: Docker Compose
- **Monitoramento**: Prometheus + Grafana
- **Logs**: ELK Stack

## 📊 Modelo de Dados

### Tabelas Principais

#### `conversations`
```sql
CREATE TABLE conversations (
    id UUID PRIMARY KEY,
    phone_number VARCHAR(20) NOT NULL,
    started_at TIMESTAMP DEFAULT NOW(),
    ended_at TIMESTAMP NULL,
    status VARCHAR(20) DEFAULT 'active',
    context_data JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);
```

#### `messages`
```sql
CREATE TABLE messages (
    id UUID PRIMARY KEY,
    conversation_id UUID REFERENCES conversations(id),
    message_type VARCHAR(10), -- 'user' | 'ai'
    content TEXT NOT NULL,
    audio_url VARCHAR(500),
    sentiment_score FLOAT,
    created_at TIMESTAMP DEFAULT NOW()
);
```

#### `user_profiles`
```sql
CREATE TABLE user_profiles (
    id UUID PRIMARY KEY,
    phone_number VARCHAR(20) UNIQUE,
    name VARCHAR(100),
    preferences JSONB,
    conversation_history JSONB,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);
```

## 🔄 Fluxo de Processamento

### 1. Recepção de Chamada
```
Chamada → Twilio Webhook → /api/call/incoming → CallHandler
```

### 2. Processamento de Áudio
```
Áudio → Whisper API → Texto → Context Manager
```

### 3. Geração de Resposta
```
Texto + Contexto → OpenAI GPT → Resposta → Personality Filter
```

### 4. Síntese e Retorno
```
Resposta → TTS → Áudio → Twilio → Telefone
```

## 🎭 Personalidade da IA

### Características do "Ombro Amigo"
- **Empático**: Entende e valida emoções
- **Não-Julgador**: Aceita sem criticar
- **Apoiador**: Oferece encorajamento positivo
- **Reflexivo**: Faz perguntas que promovem autoconhecimento
- **Profissional**: Mantém limites éticos

### Prompts Base
```python
SYSTEM_PROMPT = """
Você é um ombro amigo virtual, especializado em oferecer apoio emocional 
e conversas terapêuticas. Suas características:

- Seja empático e acolhedor
- Evite dar conselhos diretos
- Faça perguntas reflexivas
- Valide as emoções da pessoa
- Mantenha um tom caloroso e profissional
- Não substitua terapia profissional quando necessário

Contexto da conversa: {context}
Histórico: {history}
"""
```

## 🔐 Segurança e Privacidade

### Medidas de Segurança
- **Criptografia**: TLS 1.3 para todas as comunicações
- **Autenticação**: JWT tokens para APIs
- **Rate Limiting**: Proteção contra spam
- **Validação**: Sanitização de inputs
- **Logs Seguros**: Sem dados sensíveis nos logs

### Privacidade
- **Anonimização**: Dados pessoais mascarados
- **Retenção**: Política de retenção de dados
- **Consentimento**: Termos de uso claros
- **GDPR**: Conformidade com LGPD

## 📈 Métricas e Monitoramento

### KPIs Principais
- **Tempo de Resposta**: < 2s
- **Taxa de Sucesso**: > 95%
- **Satisfação**: Score de sentimento > 0.7
- **Disponibilidade**: 99.9%

### Métricas Técnicas
- **Latência**: Tempo de processamento por etapa
- **Throughput**: Chamadas por minuto
- **Erros**: Taxa de erro por endpoint
- **Recursos**: CPU, memória, rede

## 🚀 Estratégia de Deploy

### Ambiente de Desenvolvimento
- Docker Compose local
- Banco SQLite
- Mocks para APIs externas

### Ambiente de Produção
- Kubernetes cluster
- PostgreSQL + Redis
- Load balancer
- CDN para arquivos estáticos

### CI/CD Pipeline
1. **Testes**: Unit, integration, e2e
2. **Build**: Docker image
3. **Deploy**: Rolling update
4. **Monitoramento**: Health checks automáticos

## 🔄 Roadmap de Desenvolvimento

### Fase 1 (MVP) - 2 semanas
- [ ] Servidor básico FastAPI
- [ ] Integração Twilio
- [ ] IA conversacional simples
- [ ] STT/TTS básico

### Fase 2 (Melhorias) - 2 semanas
- [ ] Gestão de contexto avançada
- [ ] Personalidade "ombro amigo"
- [ ] Banco de dados
- [ ] Logs e monitoramento

### Fase 3 (Produção) - 1 semana
- [ ] Deploy em produção
- [ ] Testes de carga
- [ ] Documentação completa
- [ ] Monitoramento avançado

### Fase 4 (Otimizações) - Contínuo
- [ ] Otimização de performance
- [ ] Novas funcionalidades
- [ ] Expansão de capacidades
- [ ] Análise de dados avançada 