from fastapi import FastAPI

app=FastAPI()

@app.get('/')
def read_root():
    return {"hello":"world"}

@app.get('/echo')
def echo(echo:str)->dict:
    return {"echo":echo}

@app.get('/health')
def health()->dict:
    return {"status":"ok"}