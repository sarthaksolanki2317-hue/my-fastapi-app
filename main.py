from fastapi import FastAPI
app=FastAPI()
@app.get("/")
def read_root():
    return{"message":"Bhai,FastAPI chal gaya!"}
@app.get("/greet/{naam}")
def greet_user(naam:str):
    return{"message":f"Namaste{naam},kaise ho bhai?"}
