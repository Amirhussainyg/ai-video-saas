import uuid
from pathlib import Path

from fastapi import FastAPI, File, Form, HTTPException, UploadFile

app = FastAPI(title="AI Video SaaS")

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

# Temporary in-memory storage. Later this moves to a real database (RDS).
jobs: dict[str, dict] = {}


@app.get("/")
def root():
    return {"message": "AI Video SaaS is running"}


@app.get("/health")
def health():
    return {"status": "ok"}


async def save_photos(files: list[UploadFile], folder: Path, prefix: str) -> list[str]:
    saved = []
    for index, photo in enumerate(files):
        if not (photo.content_type or "").startswith("image/"):
            raise HTTPException(status_code=400, detail=f"{photo.filename} is not an image")
        extension = Path(photo.filename or "").suffix or ".jpg"
        path = folder / f"{prefix}_{index}{extension}"
        path.write_bytes(await photo.read())
        saved.append(path.name)
    return saved


@app.post("/videos")
async def create_video(
    content: str = Form(...),
    speaker_photos: list[UploadFile] = File(...),
    environment_photos: list[UploadFile] = File(...),
):
    if len(speaker_photos) > 4:
        raise HTTPException(status_code=400, detail="Maximum 4 speaker photos")

    job_id = str(uuid.uuid4())
    job_folder = UPLOAD_DIR / job_id
    job_folder.mkdir()

    speaker_files = await save_photos(speaker_photos, job_folder, "speaker")
    environment_files = await save_photos(environment_photos, job_folder, "environment")

    # FAKE GENERATOR: pretends the video is ready right away.
    # In later stages this becomes a real workflow on AWS.
    jobs[job_id] = {
        "job_id": job_id,
        "content": content,
        "speaker_photos": speaker_files,
        "environment_photos": environment_files,
        "status": "completed",
        "video_url": f"/fake-videos/{job_id}.mp4",
    }
    return jobs[job_id]


@app.get("/videos/{job_id}")
def get_video(job_id: str):
    job = jobs.get(job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return job
    