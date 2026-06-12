from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.health import router as health_router
from routes.upload import router as upload_router
from routes.chat   import router as chat_router
# Creates the FastAPI app instance
app = FastAPI(title="DocChat API")
# Allows the React frontend to communicate with this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_methods = ["*"],
    allow_headers = ["*"],
)
# Connects all routers to the main app
app.include_router(health_router)
app.include_router(upload_router)
app.include_router(chat_router)