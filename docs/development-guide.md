# 🛠️ Guia de Desenvolvimento - Psico IA Conversacional

## 📋 Pré-requisitos

### Ferramentas Necessárias
- **Python**: 3.11+
- **Docker**: 20.10+
- **Git**: 2.30+
- **VS Code**: Recomendado com extensões Python

### Contas e APIs
- **Twilio**: Para telefonia
- **OpenAI**: Para IA conversacional
- **ElevenLabs**: Para TTS (opcional)

## 🏗️ Estrutura do Projeto

### Organização de Pastas
```
psico/
├── docs/                          # Documentação
│   ├── technical-spec.md          # Especificação técnica
│   ├── development-guide.md       # Este arquivo
│   ├── api-reference.md           # Referência da API
│   └── deploy-guide.md            # Guia de deploy
├── src/                           # Código fonte
│   ├── server/                    # Servidor principal
│   │   ├── main.py               # Entry point
│   │   ├── app.py                # FastAPI app
│   │   ├── routes/               # Endpoints
│   │   ├── middleware/           # Middlewares
│   │   └── utils/                # Utilitários
│   ├── ai/                       # Módulos de IA
│   │   ├── conversation.py       # Lógica de conversação
│   │   ├── context_manager.py    # Gestão de contexto
│   │   ├── personality.py        # Personalidade da IA
│   │   └── prompts.py           # Templates de prompts
│   ├── telephony/                # Integração telefônica
│   │   ├── twilio_client.py      # Cliente Twilio
│   │   ├── call_handler.py       # Processamento de chamadas
│   │   └── audio_processor.py    # Processamento de áudio
│   └── database/                 # Camada de dados
│       ├── models.py             # Modelos SQLAlchemy
│       ├── repositories.py       # Repositórios
│       └── connection.py         # Configuração DB
├── config/                       # Configurações
│   ├── settings.py               # Configurações da app
│   └── logging.py                # Configuração de logs
├── tests/                        # Testes
│   ├── unit/                     # Testes unitários
│   ├── integration/              # Testes de integração
│   └── e2e/                      # Testes end-to-end
├── scripts/                      # Scripts utilitários
├── docker/                       # Arquivos Docker
├── requirements.txt              # Dependências Python
├── requirements-dev.txt          # Dependências de desenvolvimento
├── .env.example                  # Exemplo de variáveis de ambiente
├── .gitignore                    # Arquivos ignorados pelo Git
├── docker-compose.yml            # Orquestração Docker
└── README.md                     # Documentação principal
```

## 🐍 Padrões Python

### Convenções de Código
- **PEP 8**: Seguir padrões de estilo
- **Type Hints**: Usar sempre que possível
- **Docstrings**: Documentar todas as funções
- **Nomes Descritivos**: Variáveis e funções claras

### Exemplo de Código
```python
from typing import Optional, List
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class ConversationManager:
    """
    Gerencia conversas entre usuários e IA.
    
    Responsável por manter contexto, histórico e personalidade
    da conversa.
    """
    
    def __init__(self, user_id: str, personality: str = "ombro_amigo"):
        self.user_id = user_id
        self.personality = personality
        self.context: List[dict] = []
        self._logger = logger.getChild(f"user_{user_id}")
    
    async def process_message(
        self, 
        message: str, 
        sentiment: Optional[float] = None
    ) -> str:
        """
        Processa mensagem do usuário e retorna resposta da IA.
        
        Args:
            message: Texto da mensagem do usuário
            sentiment: Score de sentimento (opcional)
            
        Returns:
            Resposta da IA
            
        Raises:
            AIProcessingError: Erro no processamento da IA
        """
        try:
            self._logger.info(f"Processando mensagem: {message[:50]}...")
            
            # Adiciona ao contexto
            self.context.append({
                "role": "user",
                "content": message,
                "timestamp": datetime.utcnow(),
                "sentiment": sentiment
            })
            
            # Gera resposta
            response = await self._generate_ai_response()
            
            # Adiciona resposta ao contexto
            self.context.append({
                "role": "assistant", 
                "content": response,
                "timestamp": datetime.utcnow()
            })
            
            return response
            
        except Exception as e:
            self._logger.error(f"Erro ao processar mensagem: {e}")
            raise AIProcessingError(f"Falha no processamento: {e}")
```

## 🧪 Testes

### Estrutura de Testes
```python
# tests/unit/test_conversation_manager.py
import pytest
from unittest.mock import AsyncMock, patch
from src.ai.conversation import ConversationManager

class TestConversationManager:
    """Testes para ConversationManager."""
    
    @pytest.fixture
    def manager(self):
        """Fixture para ConversationManager."""
        return ConversationManager("test_user")
    
    @pytest.mark.asyncio
    async def test_process_message_success(self, manager):
        """Testa processamento bem-sucedido de mensagem."""
        with patch('src.ai.conversation.openai.ChatCompletion.create') as mock_openai:
            mock_openai.return_value = AsyncMock(
                choices=[{"message": {"content": "Resposta da IA"}}]
            )
            
            response = await manager.process_message("Olá, como você está?")
            
            assert response == "Resposta da IA"
            assert len(manager.context) == 2  # user + assistant
    
    @pytest.mark.asyncio
    async def test_process_message_error(self, manager):
        """Testa tratamento de erro no processamento."""
        with patch('src.ai.conversation.openai.ChatCompletion.create') as mock_openai:
            mock_openai.side_effect = Exception("API Error")
            
            with pytest.raises(AIProcessingError):
                await manager.process_message("Teste")
```

### Comandos de Teste
```bash
# Executar todos os testes
pytest

# Executar com coverage
pytest --cov=src --cov-report=html

# Executar testes específicos
pytest tests/unit/test_conversation_manager.py

# Executar testes de integração
pytest tests/integration/
```

## 🔧 Configuração de Desenvolvimento

### Setup Local
```bash
# 1. Clone o repositório
git clone <repository-url>
cd psico

# 2. Crie ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows

# 3. Instale dependências
pip install -r requirements.txt
pip install -r requirements-dev.txt

# 4. Configure variáveis de ambiente
cp .env.example .env
# Edite .env com suas credenciais

# 5. Execute migrações
alembic upgrade head

# 6. Inicie o servidor
python src/server/main.py
```

### Docker Development
```bash
# Build e execução
docker-compose up --build

# Executar testes no container
docker-compose exec app pytest

# Acessar logs
docker-compose logs -f app
```

## 📝 Padrões de Commit

### Convenção de Commits
```
<tipo>(<escopo>): <descrição>

[corpo opcional]

[rodapé opcional]
```

### Tipos de Commit
- **feat**: Nova funcionalidade
- **fix**: Correção de bug
- **docs**: Documentação
- **style**: Formatação de código
- **refactor**: Refatoração
- **test**: Adição/modificação de testes
- **chore**: Tarefas de manutenção

### Exemplos
```bash
feat(ai): adiciona personalidade ombro amigo
fix(telephony): corrige processamento de áudio
docs(api): atualiza documentação dos endpoints
test(conversation): adiciona testes de contexto
```

## 🔍 Code Review

### Checklist de Review
- [ ] Código segue padrões PEP 8
- [ ] Type hints implementados
- [ ] Docstrings presentes
- [ ] Testes escritos e passando
- [ ] Logs apropriados adicionados
- [ ] Tratamento de erros adequado
- [ ] Performance considerada
- [ ] Segurança verificada

### Processo de Review
1. **Criar Pull Request** com descrição clara
2. **Revisar código** seguindo checklist
3. **Executar testes** automaticamente
4. **Aprovar** após validação
5. **Merge** apenas após aprovação

## 🚀 Deploy

### Ambiente de Desenvolvimento
```bash
# Build da imagem
docker build -t psico:dev .

# Execução local
docker run -p 8000:8000 psico:dev
```

### Ambiente de Produção
```bash
# Build para produção
docker build -f docker/Dockerfile.prod -t psico:prod .

# Deploy com docker-compose
docker-compose -f docker-compose.prod.yml up -d
```

## 📊 Monitoramento

### Logs Estruturados
```python
import structlog

logger = structlog.get_logger()

# Exemplo de log estruturado
logger.info(
    "message_processed",
    user_id="user_123",
    message_length=50,
    processing_time=1.2,
    sentiment_score=0.8
)
```

### Métricas Importantes
- **Tempo de resposta** da IA
- **Taxa de erro** por endpoint
- **Uso de recursos** (CPU, memória)
- **Qualidade** das respostas (sentiment score)

## 🔐 Segurança

### Boas Práticas
- **Validação de Input**: Sempre validar dados de entrada
- **Sanitização**: Limpar dados antes do processamento
- **Rate Limiting**: Proteger contra spam
- **Logs Seguros**: Não logar dados sensíveis
- **HTTPS**: Sempre usar em produção

### Exemplo de Validação
```python
from pydantic import BaseModel, validator
from typing import Optional

class CallRequest(BaseModel):
    phone_number: str
    message: str
    user_id: Optional[str] = None
    
    @validator('phone_number')
    def validate_phone(cls, v):
        if not v.startswith('+55'):
            raise ValueError('Número deve ser brasileiro (+55)')
        return v
    
    @validator('message')
    def validate_message(cls, v):
        if len(v) > 1000:
            raise ValueError('Mensagem muito longa')
        return v.strip()
```

## 🤝 Contribuição

### Processo de Contribuição
1. **Fork** do repositório
2. **Criar branch** para feature/fix
3. **Desenvolver** seguindo padrões
4. **Testar** localmente
5. **Criar Pull Request**
6. **Aguardar review** e aprovação

### Comunicação
- **Issues**: Para bugs e features
- **Discussions**: Para debates e ideias
- **Wiki**: Para documentação adicional

## 📚 Recursos Adicionais

### Documentação Externa
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Twilio Python SDK](https://www.twilio.com/docs/libraries/python)
- [OpenAI API Reference](https://platform.openai.com/docs/api-reference)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)

### Ferramentas Recomendadas
- **Pre-commit**: Hooks para qualidade de código
- **Black**: Formatação automática
- **isort**: Organização de imports
- **flake8**: Linting
- **mypy**: Verificação de tipos 