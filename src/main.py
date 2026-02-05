from fastapi import FastAPI

from src.config import settings
from src.presentation.api import router
from src.presentation.api.error_handlers import domain_exception_handler, value_error_handler
from src.domain.exceptions import DomainException


app = FastAPI(
    title="Apple Tree API",
    description="FastAPI project for managing apple trees",
    version="1.0.0",
    debug=settings.debug
)

app.add_exception_handler(DomainException, domain_exception_handler)
app.add_exception_handler(ValueError, value_error_handler)

app.include_router(router, tags=["Apple Tree"])


@app.get("/", tags=["Health"])
async def health_check():
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "src.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )
