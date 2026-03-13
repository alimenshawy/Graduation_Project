from fastapi import FastAPI                            # FastAPI framework for building the web application
from fastapi.middleware.cors import CORSMiddleware    # CORS middleware for cross-origin request handling
from app.core.config import settings                  # Global application settings and configurations

from app.api import auth, boats, bookings, nile       # API endpoint routers for different features
from app.websocket import tracking                    # WebSocket router for real-time boat tracking

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
)

# Set up CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix=f"{settings.API_V1_STR}/auth", tags=["auth"])
app.include_router(boats.router, prefix=f"{settings.API_V1_STR}/boats", tags=["boats"])
app.include_router(bookings.router, prefix=f"{settings.API_V1_STR}/bookings", tags=["bookings"])
app.include_router(nile.router, prefix=f"{settings.API_V1_STR}/nile", tags=["nile"])
app.include_router(tracking.router, prefix="/ws/track", tags=["websocket"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Nile River Navigation API"}
