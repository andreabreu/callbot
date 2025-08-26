# 🚀 Guia de Deploy - Psico IA Conversacional

## 📋 Pré-requisitos

### Ferramentas Necessárias
- **Docker**: 20.10+
- **Docker Compose**: 2.0+
- **Git**: 2.30+
- **Python**: 3.11+ (para desenvolvimento local)

### Contas e Serviços
- **Twilio**: Conta ativa com número de telefone
- **OpenAI**: API key válida
- **ElevenLabs**: Para TTS avançado (opcional)
- **Servidor/Cloud**: Para produção

## 🏠 Desenvolvimento Local

### 1. Setup Inicial

```bash
# Clone o repositório
git clone <repository-url>
cd psico

# Copie arquivo de configuração
cp .env.example .env

# Edite as variáveis de ambiente
nano .env
```

### 2. Configuração do .env

```env
# ===== CONFIGURAÇÕES DO SERVIDOR =====
DEBUG=True
PORT=8000
HOST=0.0.0.0
SECRET_KEY=your-secret-key-here
ENVIRONMENT=development

# ===== BANCO DE DADOS =====
DATABASE_URL=sqlite:///./psico.db
# Para PostgreSQL: postgresql://user:pass@localhost/psico

# ===== TWILIO =====
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=+5511999999999
TARGET_PHONE_NUMBER=+5511999999999

# ===== OPENAI =====
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4
OPENAI_MAX_TOKENS=1000

# ===== ELEVENLABS (OPCIONAL) =====
ELEVENLABS_API_KEY=your_elevenlabs_key
ELEVENLABS_VOICE_ID=voice_id_here

# ===== REDIS (OPCIONAL) =====
REDIS_URL=redis://localhost:6379

# ===== LOGS =====
LOG_LEVEL=INFO
LOG_FILE=logs/psico.log
```

### 3. Execução com Docker

```bash
# Build das imagens
docker-compose build

# Executar serviços
docker-compose up -d

# Ver logs
docker-compose logs -f app

# Parar serviços
docker-compose down
```

### 4. Execução Local (Sem Docker)

```bash
# Criar ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows

# Instalar dependências
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Executar migrações
alembic upgrade head

# Iniciar servidor
python src/server/main.py
```

### 5. Verificação

```bash
# Health check
curl http://localhost:8000/health

# Testar endpoint de chamada
curl -X POST http://localhost:8000/api/call/incoming \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "CallSid=test&From=+5511999999999&To=+5511999999999"
```

## ☁️ Deploy em Produção

### Opção 1: Docker Compose (Recomendado)

#### 1. Preparar Servidor

```bash
# Atualizar sistema
sudo apt update && sudo apt upgrade -y

# Instalar Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Instalar Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Criar usuário para aplicação
sudo useradd -m -s /bin/bash psico
sudo usermod -aG docker psico
```

#### 2. Configurar Aplicação

```bash
# Mudar para usuário psico
sudo su - psico

# Clone do repositório
git clone <repository-url> /home/psico/psico
cd /home/psico/psico

# Configurar variáveis de produção
cp .env.example .env.prod
nano .env.prod
```

#### 3. Configuração de Produção

```env
# ===== CONFIGURAÇÕES DO SERVIDOR =====
DEBUG=False
PORT=8000
HOST=0.0.0.0
SECRET_KEY=your-very-secure-secret-key
ENVIRONMENT=production

# ===== BANCO DE DADOS =====
DATABASE_URL=postgresql://psico:password@localhost/psico_prod

# ===== TWILIO =====
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=+5511999999999
TARGET_PHONE_NUMBER=+5511999999999

# ===== OPENAI =====
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4
OPENAI_MAX_TOKENS=1000

# ===== REDIS =====
REDIS_URL=redis://localhost:6379

# ===== LOGS =====
LOG_LEVEL=WARNING
LOG_FILE=/var/log/psico/app.log

# ===== SEGURANÇA =====
ALLOWED_HOSTS=your-domain.com,api.your-domain.com
CORS_ORIGINS=https://your-domain.com
```

#### 4. Deploy com Docker Compose

```bash
# Build para produção
docker-compose -f docker-compose.prod.yml build

# Executar em background
docker-compose -f docker-compose.prod.yml up -d

# Verificar status
docker-compose -f docker-compose.prod.yml ps

# Ver logs
docker-compose -f docker-compose.prod.yml logs -f
```

### Opção 2: Kubernetes

#### 1. Configurar Cluster

```bash
# Instalar kubectl
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
sudo install -o root -g root -m 0755 kubectl /usr/local/bin/kubectl

# Configurar namespace
kubectl create namespace psico
kubectl config set-context --current --namespace=psico
```

#### 2. ConfigMaps e Secrets

```yaml
# k8s/configmap.yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: psico-config
data:
  DATABASE_URL: "postgresql://psico:password@postgres-service:5432/psico_prod"
  REDIS_URL: "redis://redis-service:6379"
  LOG_LEVEL: "WARNING"
```

```yaml
# k8s/secrets.yaml
apiVersion: v1
kind: Secret
metadata:
  name: psico-secrets
type: Opaque
data:
  TWILIO_ACCOUNT_SID: <base64-encoded>
  TWILIO_AUTH_TOKEN: <base64-encoded>
  OPENAI_API_KEY: <base64-encoded>
  SECRET_KEY: <base64-encoded>
```

#### 3. Deploy da Aplicação

```yaml
# k8s/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: psico-app
spec:
  replicas: 3
  selector:
    matchLabels:
      app: psico
  template:
    metadata:
      labels:
        app: psico
    spec:
      containers:
      - name: psico
        image: psico:latest
        ports:
        - containerPort: 8000
        envFrom:
        - configMapRef:
            name: psico-config
        - secretRef:
            name: psico-secrets
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "1Gi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 5
```

#### 4. Service e Ingress

```yaml
# k8s/service.yaml
apiVersion: v1
kind: Service
metadata:
  name: psico-service
spec:
  selector:
    app: psico
  ports:
  - protocol: TCP
    port: 80
    targetPort: 8000
  type: ClusterIP
```

```yaml
# k8s/ingress.yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: psico-ingress
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  rules:
  - host: api.psico.com.br
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: psico-service
            port:
              number: 80
```

### Opção 3: Cloud Providers

#### AWS (ECS Fargate)

```bash
# Instalar AWS CLI
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install

# Configurar credenciais
aws configure

# Deploy com ECS
aws ecs create-cluster --cluster-name psico-cluster
aws ecs register-task-definition --cli-input-json file://task-definition.json
aws ecs create-service --cluster psico-cluster --service-name psico-service --task-definition psico:1
```

#### Google Cloud (Cloud Run)

```bash
# Instalar gcloud CLI
curl https://sdk.cloud.google.com | bash
exec -l $SHELL

# Configurar projeto
gcloud config set project your-project-id

# Build e deploy
gcloud builds submit --tag gcr.io/your-project-id/psico
gcloud run deploy psico --image gcr.io/your-project-id/psico --platform managed
```

## 🔧 Configuração de Banco de Dados

### PostgreSQL

```bash
# Instalar PostgreSQL
sudo apt install postgresql postgresql-contrib

# Criar usuário e banco
sudo -u postgres psql
CREATE USER psico WITH PASSWORD 'secure_password';
CREATE DATABASE psico_prod OWNER psico;
GRANT ALL PRIVILEGES ON DATABASE psico_prod TO psico;
\q

# Executar migrações
alembic upgrade head
```

### Redis (Cache)

```bash
# Instalar Redis
sudo apt install redis-server

# Configurar Redis
sudo nano /etc/redis/redis.conf
# Adicionar: requirepass your_redis_password

# Reiniciar Redis
sudo systemctl restart redis
```

## 🔒 Configuração de Segurança

### SSL/TLS com Let's Encrypt

```bash
# Instalar Certbot
sudo apt install certbot

# Obter certificado
sudo certbot certonly --standalone -d api.psico.com.br

# Configurar renovação automática
sudo crontab -e
# Adicionar: 0 12 * * * /usr/bin/certbot renew --quiet
```

### Firewall

```bash
# Configurar UFW
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
```

### Nginx (Reverse Proxy)

```nginx
# /etc/nginx/sites-available/psico
server {
    listen 80;
    server_name api.psico.com.br;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name api.psico.com.br;

    ssl_certificate /etc/letsencrypt/live/api.psico.com.br/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/api.psico.com.br/privkey.pem;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## 📊 Monitoramento

### Prometheus + Grafana

```yaml
# docker-compose.monitoring.yml
version: '3.8'
services:
  prometheus:
    image: prom/prometheus
    ports:
      - "9090:9090"
    volumes:
      - ./monitoring/prometheus.yml:/etc/prometheus/prometheus.yml

  grafana:
    image: grafana/grafana
    ports:
      - "3000:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=admin
```

### Logs Centralizados

```yaml
# docker-compose.logging.yml
version: '3.8'
services:
  elasticsearch:
    image: docker.elastic.co/elasticsearch/elasticsearch:7.17.0

  logstash:
    image: docker.elastic.co/logstash/logstash:7.17.0

  kibana:
    image: docker.elastic.co/kibana/kibana:7.17.0
    ports:
      - "5601:5601"
```

## 🔄 CI/CD Pipeline

### GitHub Actions

```yaml
# .github/workflows/deploy.yml
name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Run tests
      run: |
        docker-compose -f docker-compose.test.yml up --build --abort-on-container-exit

  deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
    - name: Deploy to server
      uses: appleboy/ssh-action@v0.1.4
      with:
        host: ${{ secrets.HOST }}
        username: ${{ secrets.USERNAME }}
        key: ${{ secrets.KEY }}
        script: |
          cd /home/psico/psico
          git pull origin main
          docker-compose -f docker-compose.prod.yml up -d --build
```

## 🚨 Troubleshooting

### Problemas Comuns

#### 1. Aplicação não inicia
```bash
# Verificar logs
docker-compose logs app

# Verificar variáveis de ambiente
docker-compose exec app env | grep -E "(DATABASE|TWILIO|OPENAI)"

# Verificar conectividade
docker-compose exec app ping google.com
```

#### 2. Erro de banco de dados
```bash
# Verificar conexão
docker-compose exec app python -c "from src.database.connection import engine; print(engine.execute('SELECT 1').scalar())"

# Executar migrações
docker-compose exec app alembic upgrade head
```

#### 3. Twilio não conecta
```bash
# Verificar credenciais
docker-compose exec app python -c "import os; print('TWILIO_SID:', os.getenv('TWILIO_ACCOUNT_SID')[:10] + '...')"

# Testar webhook
curl -X POST https://your-domain.com/api/call/incoming \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "CallSid=test&From=+5511999999999"
```

### Comandos Úteis

```bash
# Reiniciar serviços
docker-compose restart

# Ver uso de recursos
docker stats

# Backup do banco
docker-compose exec postgres pg_dump -U psico psico_prod > backup.sql

# Restaurar backup
docker-compose exec -T postgres psql -U psico psico_prod < backup.sql

# Limpar logs antigos
docker system prune -f
```

## 📈 Escalabilidade

### Auto-scaling

```yaml
# k8s/hpa.yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: psico-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: psico-app
  minReplicas: 2
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
```

### Load Balancer

```yaml
# k8s/service-lb.yaml
apiVersion: v1
kind: Service
metadata:
  name: psico-lb
spec:
  type: LoadBalancer
  selector:
    app: psico
  ports:
  - port: 80
    targetPort: 8000
```

## 🔄 Backup e Recuperação

### Backup Automático

```bash
#!/bin/bash
# /home/psico/backup.sh

DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/home/psico/backups"

# Backup do banco
docker-compose exec -T postgres pg_dump -U psico psico_prod > $BACKUP_DIR/db_$DATE.sql

# Backup de logs
tar -czf $BACKUP_DIR/logs_$DATE.tar.gz /var/log/psico/

# Limpar backups antigos (manter 7 dias)
find $BACKUP_DIR -name "*.sql" -mtime +7 -delete
find $BACKUP_DIR -name "*.tar.gz" -mtime +7 -delete
```

### Cron Job para Backup

```bash
# Adicionar ao crontab
0 2 * * * /home/psico/backup.sh >> /var/log/backup.log 2>&1
``` 