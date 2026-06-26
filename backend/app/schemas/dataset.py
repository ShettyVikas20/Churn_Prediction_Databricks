from pydantic import BaseModel


class UploadResponse(BaseModel):

    dataset_name: str

    volume_path: str

    status: str