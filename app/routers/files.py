from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import crud, models, schemas, s3
from ..database import get_db
from ..dependencies import get_active_user
from ..cache import cache_response

router = APIRouter(prefix="/files", tags=["files"])

@router.post("/upload", response_model=schemas.FileResponse)
async def upload_file(
    file: UploadFile = File(...),
    post_id: int = None,
    current_user: models.User = Depends(get_active_user),
    db: Session = Depends(get_db)
):
    # Upload file to S3
    file_info = await s3.upload_file(file)
    
    # Create file record in database
    db_file = models.File(
        filename=file_info["filename"],
        s3_key=file_info["s3_key"],
        content_type=file_info["content_type"],
        size=file_info["size"],
        owner_id=current_user.id,
        post_id=post_id
    )
    db.add(db_file)
    db.commit()
    db.refresh(db_file)
    return db_file

@router.get("/", response_model=List[schemas.FileResponse])
@cache_response(expire=300)  # Cache for 5 minutes
async def list_files(
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(get_active_user),
    db: Session = Depends(get_db)
):
    files = db.query(models.File).filter(
        models.File.owner_id == current_user.id
    ).offset(skip).limit(limit).all()
    return files

@router.get("/{file_id}/download-url")
async def get_download_url(
    file_id: int,
    current_user: models.User = Depends(get_active_user),
    db: Session = Depends(get_db)
):
    file = db.query(models.File).filter(
        models.File.id == file_id,
        models.File.owner_id == current_user.id
    ).first()
    
    if not file:
        raise HTTPException(status_code=404, detail="File not found")
    
    url = s3.get_file_url(file.s3_key)
    return {"download_url": url}

@router.delete("/{file_id}")
async def delete_file(
    file_id: int,
    current_user: models.User = Depends(get_active_user),
    db: Session = Depends(get_db)
):
    file = db.query(models.File).filter(
        models.File.id == file_id,
        models.File.owner_id == current_user.id
    ).first()
    
    if not file:
        raise HTTPException(status_code=404, detail="File not found")
    
    # Delete from S3
    s3.delete_file(file.s3_key)
    
    # Delete from database
    db.delete(file)
    db.commit()
    
    return {"message": "File deleted successfully"}
