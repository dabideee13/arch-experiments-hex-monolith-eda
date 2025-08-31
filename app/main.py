from fastapi import FastAPI
from app.settings import settings
from app.logging_conf import configure_logging
from app.adapters.inbound.api.router import router as api_router

configure_logging(settings.LOG_LEVEL)
app = FastAPI(title="Arch Experiment - Modular Monolith, Hexagonal, EDA")
app.include_router(api_router)