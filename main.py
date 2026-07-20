from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI(title="Test App", description="Render 部署测试")

@app.get("/")
def root():
    return {"message": "Hello from Render!", "status": "ok"}

@app.get("/info")
def info():
    return {
        "app": "FastAPI on Render",
        "version": "1.0.0",
        "python": "3.11",
    }

@app.get("/page", response_class=HTMLResponse)
def page():
    return """
    <!DOCTYPE html>
    <html>
    <head><meta charset="utf-8"><title>Test</title>
    <style>body{font-family:sans-serif;max-width:600px;margin:50px auto;text-align:center}
    h1{color:#333}.badge{background:#4CAF50;color:#fff;padding:4px 12px;border-radius:4px}</style>
    </head>
    <body>
    <h1>🚀 Render 部署成功</h1>
    <p>这是 FastAPI 测试页面</p>
    <p><span class="badge">Online</span></p>
    <p><small>Powered by Render + FastAPI</small></p>
    </body></html>
    """

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
