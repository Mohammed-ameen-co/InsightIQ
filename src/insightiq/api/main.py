from fastapi import FastAPI

app = FastAPI(
    title="InsightIQ API",
    description="AI-powerd Business Data Assistant",
    version="2.0.0"
)

@app.get("/")
def root():
    return{
        "message":"Welcome to InsightIQ API",
        "status":"running"
    }

@app.get("/health")
def health_check():
    return{
        "status":"healthy"
    }
