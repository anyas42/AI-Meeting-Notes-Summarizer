from fastapi import FastAPI, UploadFile, File
import shutil
import os

app = FastAPI()

# Create uploads folder automatically
os.makedirs("uploads", exist_ok=True)

# Home route
@app.get("/")
def home():
    return {"message": "AI Meeting Notes Summarizer API is working"}

# Upload + summarize route
@app.post("/summarize")
async def summarize_meeting(file: UploadFile = File(...)):

    # Save uploaded file
    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Temporary response
    return {
        "filename": file.filename,
        "message": "File uploaded successfully"
    }
