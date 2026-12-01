from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def hola():
    return {"mensaje": "Mi equipo está listo"}
