from fastapi import FastAPI

app = FastAPI(title="To-Do API", version="1.0.0")

@app.get("/")
def read_root():
    return {"message": "Welcome to the To-Do API 🚀"}
