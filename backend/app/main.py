from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Fullstack API")
app = FastAPI()
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
@app.get("/")
def read_root():
    return {"hello": "world"}



# cho phép frontend React gọi
origins = [
    "http://localhost:5173",   # Vite default
    "http://127.0.0.1:5173"
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "API is running"}

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.get("/api/items")
def get_items():
    return [
        {"id": 1, "name": "Item A"},
        {"id": 2, "name": "Item B"},
    ]
