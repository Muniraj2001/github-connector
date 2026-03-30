from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from app.routes.github_routes import router

app = FastAPI(
    title="GitHub Connector API",
    description="A simple GitHub cloud connector using FastAPI",
    version="1.0.0"
)


@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")


app.include_router(router)