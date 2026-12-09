from fastapi import APIRouter

router = APIRouter(tags=["Salud"])


@router.get("/health", summary="Estado del servicio")
def salud() -> dict[str, str]:
    """Comprobación rápida de que la API está viva."""
    return {"status": "ok"}
