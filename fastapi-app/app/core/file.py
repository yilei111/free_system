"""文件通用能力：上传、下载。"""

import os
import shutil

from fastapi import APIRouter, UploadFile, File
from starlette.responses import FileResponse

from app.core.exceptions import CustomException
from app.core.response import Result

UPLOAD_DIR = "files"
router = APIRouter(prefix="/files")


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """上传单个文件"""
    file_location = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return Result.success("http://127.0.0.1:9090/files/download/" + file.filename)


@router.get("/download/{filename}")
async def download_file(filename: str):
    """下载文件"""
    file_path = os.path.join(UPLOAD_DIR, filename)

    if not os.path.exists(file_path):
        raise CustomException("文件不存在")

    return FileResponse(
        path=file_path,
        filename=filename,
        media_type='application/octet-stream'
    )
