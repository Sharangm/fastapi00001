from fastapi import FastAPI
from typing import Dict


app: FastAPI= FastAPI(title="Curtains!",description="A blog on curtains",version="1.0.0")

@app.get('/')

def read_root() -> Dict[str,str]:
    return {"message":"Welcome to my curtains page"}