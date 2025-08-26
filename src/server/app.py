from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.server.routes.health import router as health_router
from src.server.routes.call import router as call_router

app = FastAPI(title="Psico IA Conversacional", version="0.1.0")

# Configuração de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registro das rotas
app.include_router(health_router)
app.include_router(call_router) 