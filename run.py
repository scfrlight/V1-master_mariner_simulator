"""Single-command launcher for local, Google AI Studio, Project IDX, and Cloud Run environments."""

import os
import uvicorn
from app.config import get_settings


if __name__ == "__main__":
    settings = get_settings()
    host = os.environ.get("HOST", settings.host)
    port = int(os.environ.get("PORT", settings.port))
    uvicorn.run(
        "app.main:app",
        host=host,
        port=port,
        reload=False,
    )
