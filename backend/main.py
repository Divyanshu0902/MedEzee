from fastapi import FastAPI
from database import Base,engine,SessionLocal
import models,schemas,auth

models.Base.metadata.create_all(engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

app = FastAPI()

@app.get('/test')
async def testPage():
    return {"message":'Hello World'}


