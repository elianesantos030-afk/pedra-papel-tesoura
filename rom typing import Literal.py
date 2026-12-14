rom typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict

from api.database import criar_tabela, listar_rodadas, salvar_rodada
from api.game import calcular_resultado, sortear_jogada


app = FastAPI(title="Pedra, Papel e Tesoura")

Jogada = Literal["pedra", "papel", "tesoura"]
Resultado = Literal["vitoria", "derrota", "empate"]


class RodadaEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    jogada: Jogada


class RodadaResposta(BaseModel):
    id: int
    jogada_jogador: Jogada
    jogada_servidor: Jogada
    resultado: Resultado
    criada_em: str


criar_tabela()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/rodadas", response_model=RodadaResposta, status_code=201)
def criar_rodada(entrada: RodadaEntrada):
    jogada_jogador = entrada.jogada
    jogada_servidor = sortear_jogada()
    resultado = calcular_resultado(jogada_jogador, jogada_servidor)
    rodada = salvar_rodada(jogada_jogador, jogada_servidor, resultado)
    return rodada


@app.get("/rodadas", response_model=list[RodadaResposta])
def obter_rodadas():
    return listar_rodadas()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("api.main:app", host="0.0.0.0", port=8000)
