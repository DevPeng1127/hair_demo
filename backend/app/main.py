from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import upload, consult, generate, result
from app.core.config import settings



app = FastAPI(title=settings.PROJECT_NAME)

# CORS settings
# Allow all origins for local development sharing
origins = [
    "*",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers from the 'api' directory
app.include_router(upload.router, prefix="/api", tags=["Upload"])
app.include_router(consult.router, prefix="/api", tags=["Consult"])
app.include_router(generate.router, prefix="/api", tags=["Generate"])
app.include_router(result.router, prefix="/api", tags=["Result"])


@app.get("/")
def read_root():
    return {"message": f"Welcome to {settings.PROJECT_NAME} API"}
