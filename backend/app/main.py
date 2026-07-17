from fastapi import FastAPI

app = FastAPI(
    title="AI Engineering Assistant",
    version="1.0.0",
)

@app.get("/")
def root():
    return {
        "message": "AI Engineering Assistant running!"
    }