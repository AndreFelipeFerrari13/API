from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import List

app = FastAPI()

# -----------------------------
# MODELS
# -----------------------------

# Model do login
class LoginRequest(BaseModel):
    email: str
    password: str

# Model base dos jogos
class JogoBase(BaseModel):
    nome: str
    tipo: str
    nota: int
    review: str

# Model de resposta com ID
class JogoResponse(JogoBase):
    id: int


# -----------------------------
# BANCO EM MEMÓRIA
# -----------------------------

banco_jogos = [
    {
        "id": 1,
        "nome": "The Legend of Zelda",
        "tipo": "Aventura",
        "nota": 10,
        "review": "Um clássico absoluto."
    },
    {
        "id": 2,
        "nome": "FIFA 23",
        "tipo": "Esporte",
        "nota": 7,
        "review": "Bom para jogar com amigos."
    }
]


# -----------------------------
# ENDPOINT: LOGIN
# -----------------------------

@app.post("/login")
def login(dados: LoginRequest):

    if (
        dados.email == "usuario@esoft.com"
        and dados.password == "Abc123"
    ):
        return {
            "token": "550e8400-e29b-41d4-a716-446655440000"
        }

    raise HTTPException(
        status_code=401,
        detail="Credenciais incorretas"
    )


# -----------------------------
# ENDPOINT: LISTAR JOGOS
# -----------------------------

@app.get("/jogos", response_model=List[JogoResponse])
def listar_jogos():
    return banco_jogos


# -----------------------------
# ENDPOINT: BUSCAR JOGO POR ID
# -----------------------------

@app.get("/jogos/{id}", response_model=JogoResponse)
def buscar_jogo(id: int):

    for jogo in banco_jogos:
        if jogo["id"] == id:
            return jogo

    raise HTTPException(
        status_code=404,
        detail="Jogo não encontrado"
    )


# -----------------------------
# ENDPOINT: CRIAR JOGO
# -----------------------------

@app.post(
    "/jogos",
    status_code=status.HTTP_201_CREATED,
    response_model=JogoResponse
)
def criar_jogo(jogo: JogoBase):

    novo_id = (
        max([j["id"] for j in banco_jogos]) + 1
        if banco_jogos
        else 1
    )

    item = jogo.model_dump()
    item["id"] = novo_id

    banco_jogos.append(item)

    return item


# -----------------------------
# ENDPOINT: ATUALIZAR JOGO
# -----------------------------

@app.put("/jogos/{id}", response_model=JogoResponse)
def atualizar_jogo(id: int, jogo_atualizado: JogoBase):

    for index, jogo in enumerate(banco_jogos):

        if jogo["id"] == id:

            item = jogo_atualizado.model_dump()
            item["id"] = id

            banco_jogos[index] = item

            return item

    raise HTTPException(
        status_code=404,
        detail="Jogo não encontrado"
    )


# -----------------------------
# ENDPOINT: DELETAR JOGO
# -----------------------------

@app.delete(
    "/jogos/{id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def deletar_jogo(id: int):

    for index, jogo in enumerate(banco_jogos):

        if jogo["id"] == id:

            banco_jogos.pop(index)

            return None

    raise HTTPException(
        status_code=404,
        detail="Jogo não encontrado"
    )