from fastapi import FastAPI
from app.routes.measure import router as measure_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.include_router(measure_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "API running "}
