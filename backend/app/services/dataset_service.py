import os
import tempfile

from app.services.databricks_service import (
    upload_file_to_volume
)


async def upload_dataset(file):

    temp_dir = tempfile.gettempdir()

    temp_file_path = os.path.join(
        temp_dir,
        file.filename
    )

    with open(temp_file_path, "wb") as f:

        f.write(await file.read())

    volume_path = upload_file_to_volume(
        temp_file_path,
        file.filename
    )

    os.remove(temp_file_path)

    return {
        "dataset_name": file.filename,
        "volume_path": volume_path,
        "status": "success"
    }