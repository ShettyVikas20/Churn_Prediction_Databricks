from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File

from app.services.dataset_service import (
    upload_dataset
)

router = APIRouter(
    prefix="/datasets",
    tags=["Datasets"]
)


@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...)
):

    return await upload_dataset(file)