from fastapi import FastAPI
from src.services.processor import HighPerformanceProcessor

app = FastAPI(
    title="High Traffic Web Service",
    version="1.0.0"
)

processor = HighPerformanceProcessor()

# --------------------------
# ROOT ENDPOINT
# --------------------------
@app.get("/")
async def home():
    return {"message": "High-Traffic Web Service Running Successfully!"}

# --------------------------
# HEALTH CHECK
# --------------------------
@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "running"}

# --------------------------
# MAIN PROCESSOR ENDPOINT
# --------------------------
@app.get("/process")
async def process_item(item: str):
    result = await processor.process_item(item)
    return {"status": "success", "processed": result}
