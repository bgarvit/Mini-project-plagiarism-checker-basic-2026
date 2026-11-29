"""Vercel serverless function entry point for Plagify FastAPI app."""

from app.main import app
from mangum import Mangum

# Create ASGI handler for Vercel
handler = Mangum(app, lifespan="off")