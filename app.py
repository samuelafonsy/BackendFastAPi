import uvicorn
from fastapi import FastAPI


app  = FastAPI()

@app.get("/saudar/{nome}")
async def saudar(nome: str):
    return {"mensagem": f"Olá, {nome}!"}


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)