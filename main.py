# from fastapi import FastAPI, File, UploadFile
# import shutil
# import os

# app = FastAPI()

# UPLOAD_FOLDER = "uploads"
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# @app.post("/upload-video")
# async def upload_video(file: UploadFile = File(...)):
#     file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    
#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     return {
#         "status": "success",
#         "filename": file.filename,
#         "path": file_path
#     }

# from fastapi import FastAPI, File, UploadFile
# import uvicorn

# app = FastAPI()

# @app.post("/upload-video/")
# async def upload_video(file: UploadFile = File(...)):
#     file_location = f"uploads/{file.filename}"
#     with open(file_location, "wb") as f:
#         f.write(await file.read())
#     return {"status": "success", "filename": file.filename}

# if __name__ == "__main__":
#     uvicorn.run(app, host="0.0.0.0", port=8000)
from fastapi import FastAPI, File, UploadFile
import os

app = FastAPI()

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.post("/upload")
async def upload_video(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)
    return {"filename": file.filename, "status": "uploaded"}
