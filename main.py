from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"status": "Online", "msg": "Rodando no DevContainer"}
