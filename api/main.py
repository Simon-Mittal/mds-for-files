from fastapi import FastAPI, File, UploadFile

app = FastAPI(title="mds-for-files API", version="0.1.0")


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "safeforward"}


@app.post("/scan")
async def scan_file(file: UploadFile = File(...)):
    content = await file.read()
    return {
        "filename": file.filename,
        "size_bytes": len(content),
        "verdict": "pending_model",
        "message": "Skeleton endpoint ready for static extraction and ML inference.",
    }
