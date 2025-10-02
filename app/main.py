from fastapi import FastAPI, UploadFile, File, HTTPException, status
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from app.route import generate

app = FastAPI(
    docs_url="/doc", 
    redoc_url="/"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(generate.router, prefix='/generate', tags=['Generative'])


# app.mount("/static", StaticFiles(directory="uploads"), name="static")
