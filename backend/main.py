from fastapi import FastAPI
from routes.policy_routes import router as policy_router
from auth.auth_routes import router as auth_router
from routes.ai_routes import router as ai_router

app = FastAPI(title="COSMOS AI Backend")

app.include_router(policy_router)
app.include_router(auth_router)
app.include_router(ai_router)

@app.get("/")
def home():
    return {"message": "Welcome to COSMOS AI Backend"}