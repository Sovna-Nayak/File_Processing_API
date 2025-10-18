
# # from fastapi import FastAPI, UploadFile, File
# # from celery.result import AsyncResult
# # from tasks import process_image, process_pdf

# # app = FastAPI(title="File Processing API")

# # @app.post("/upload/image/")
# # async def upload_image(file: UploadFile = File(.c:\Users\sovna\OneDrive\src\Desktop\images\riceimg1.avif..)):
# #     file_bytes = await file.read()
# #     task = process_image.delay(file_bytes)
# #     return {"task_id": task.id, "status": "processing"}

# # @app.post("/upload/pdf/")
# # async def upload_pdf(file: UploadFile = File(...)):
# #     file_bytes = await file.read()
# #     task = process_pdf.delay(file_bytes)
# #     return {"task_id": task.id, "status": "processing"}

# # @app.get("/result/{task_id}")
# # def get_result(task_id: str):
# #     result = AsyncResult(task_id)
# #     if result.ready():
# #         return {"status": "completed", "result": result.get()}
# #     return {"status": "processing"}


import os
from fastapi import FastAPI, UploadFile, File
from celery.result import AsyncResult
from app.tasks import process_image, process_pdf
from app.celery_app import celery

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

app = FastAPI(title="File Processing API")

@app.post("/upload/image/")
async def upload_image(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    task = process_image.delay(file_path)
    return {"task_id": task.id, "status": "processing"}

@app.post("/upload/pdf/")
async def upload_pdf(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    task = process_pdf.delay(file_path)
    return {"task_id": task.id, "status": "processing"}

@app.get("/result/{task_id}")
def get_result(task_id: str):
    result = AsyncResult(task_id, app=celery)
    if result.ready():
        return {"status": "completed", "result": result.get()}
    return {"status": "processing"}