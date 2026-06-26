from databricks.sdk import WorkspaceClient

from app.core.config import settings


client = WorkspaceClient(
    host=settings.DATABRICKS_HOST,
    token=settings.DATABRICKS_TOKEN
)


def upload_file_to_volume(
    local_path: str,
    target_filename: str
):

    volume_path = (
        f"/Volumes/"
        f"{settings.CATALOG}/"
        f"{settings.SCHEMA}/"
        f"{settings.VOLUME}/"
        f"{target_filename}"
    )

    with open(local_path, "rb") as file:

        content = file.read()

        client.files.upload(
            file_path=volume_path,
            contents=content,
            overwrite=True
        )

    return volume_path