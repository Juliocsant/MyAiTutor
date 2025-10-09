from fastapi import FastAPI
from src.adapters.inbound.routers.teste_router import router as teste_router   #modificar a rota com base nas rotas criadas

app = FastAPI(
    title="MyAiTutor",
    version="0.0.1",
    description="MyAiTutor é uma plataforma para te axuliar com os estudos"
)

app.include_router(teste_router)


@app.get("/")
def root():
    return{"message":"API MyAiTutor rodando com sucesso"}