from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import API routers
from api.auth import router as auth_router
from api.learning import router as learning_router
from api.progress import router as progress_router
from api.question import router as question_router
from api.exam import router as exam_router
from api.audio import router as audio_router
app = FastAPI(
    title="LexiLearn Backend",
    version="1.0.0"
)

origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(auth_router)
app.include_router(learning_router)
app.include_router(progress_router)
app.include_router(question_router)
app.include_router(exam_router)
app.include_router(audio_router)

@app.get("/")
def home():
    return {
        "message": "LexiLearn Backend Running Successfully"
    }