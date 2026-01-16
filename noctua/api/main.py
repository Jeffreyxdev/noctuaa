from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import matches, auth, payments

app = FastAPI(title="Noctua AI API", version="0.1.0")

# CORS Setup
origins = [
    "http://localhost:5173", # Vite default port
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(matches.router, prefix="/api/matches", tags=["Matches"])
app.include_router(auth.router, prefix="/api/auth", tags=["Auth"])
app.include_router(payments.router, prefix="/api/payments", tags=["Payments"])

@app.get("/")
def read_root():
    return {"message": "Noctua AI Backend is running"}
