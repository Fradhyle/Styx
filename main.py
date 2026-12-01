from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="Styx",
    description="Metadata server for the Erebus ecosystem",
    version="0.1.0",
)


@app.get("/", response_class=HTMLResponse)
async def root() -> str:
    return """
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />
        <title>Styx</title>
    </head>
    <body>
        <a href="https://github.com/Fradhyle/Styx" target="_blank"><h1>Styx</h1></a>
        <p>Styx 개발 진행 중</p>
    </body>
    </html>
    """


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {"status": "OK"}
