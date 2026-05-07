"""Punto de entrada de la API FastAPI."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.v1.router import api_router
from app.core.config import get_settings
from app.core.database import init_db
from app.services.exceptions import BusinessRuleError, DomainError, NotFoundError


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    """Inicializa recursos antes de atender peticiones."""

    # init_db crea las tablas necesarias del MVP si no existen.
    init_db()
    yield


# settings centraliza nombre, rutas y CORS.
settings = get_settings()

# app es la instancia principal de FastAPI.
app = FastAPI(title=settings.app_name, lifespan=lifespan)

# CORSMiddleware permite que React consuma la API desde desarrollo local.
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(NotFoundError)
async def handle_not_found(_: Request, exc: NotFoundError) -> JSONResponse:
    """Convierte errores de no encontrado en HTTP 404."""

    return JSONResponse(status_code=404, content={"detail": str(exc)})


@app.exception_handler(BusinessRuleError)
async def handle_business_rule(_: Request, exc: BusinessRuleError) -> JSONResponse:
    """Convierte reglas de negocio incumplidas en HTTP 409."""

    return JSONResponse(status_code=409, content={"detail": str(exc)})


@app.exception_handler(DomainError)
async def handle_domain_error(_: Request, exc: DomainError) -> JSONResponse:
    """Convierte errores de dominio generales en HTTP 400."""

    return JSONResponse(status_code=400, content={"detail": str(exc)})


@app.get("/")
def read_root() -> dict[str, str]:
    """Devuelve una respuesta basica de salud de la API."""

    return {"message": "Ruben Dispatch API funcionando"}


# api_router expone todos los modulos bajo /api/v1.
app.include_router(api_router, prefix=settings.api_v1_prefix)
