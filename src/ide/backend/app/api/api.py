from fastapi import APIRouter
from app.api.endpoints import auth, users, patients, activities, results, lexer, parser, chat, dashboard, compiler

api_router = APIRouter()

# Public routes (no authentication required)
api_router.include_router(
    auth.router,
    prefix="/auth",
    tags=["Authentication"]
)

# Compiler Toolchain Routes (Public for testing/IDE)
api_router.include_router(
    lexer.router,
    prefix="/lexer",
    tags=["Toolchain - Lexer"]
)

api_router.include_router(
    parser.router,
    prefix="/parser",
    tags=["Toolchain - Parser"]
)

api_router.include_router(
    compiler.router,
    prefix="/compiler",
    tags=["Toolchain - Compiler"]
)

# Protected routes (authentication required)
api_router.include_router(
    users.router,
    prefix="/users",
    tags=["Users"]
)

api_router.include_router(
    patients.router,
    prefix="/patients",
    tags=["Patients"]
)

api_router.include_router(
    activities.router,
    prefix="/activities",
    tags=["Activities"]
)

api_router.include_router(
    results.router,
    prefix="/results",
    tags=["Results"]
)

api_router.include_router(
    dashboard.router,
    prefix="/dashboard",
    tags=["Dashboard"]
)

api_router.include_router(
    chat.router,
    prefix="/chat",
    tags=["Chat Assistant"]
)