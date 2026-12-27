from . import bp

@bp.get("/health")
def health():
    return {"status": "ok"}
