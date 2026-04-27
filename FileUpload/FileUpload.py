import io

from fastapi import APIRouter, Depends, HTTPException, UploadFile,Form,File
from Databases import sessionlocal
from sqlalchemy.orm import Session
from dependencies import get_db
from models import  CSVData, FileUpload as FileModel
from schemas import CSVUploadResponse, FileUploadResponse
import pandas as pd
router=APIRouter(prefix="/files", tags=["File Upload"])

@router.post("/fileupload",response_model=FileUploadResponse)
async def FileUpload(file:UploadFile=File(...),db:Session= Depends(get_db)):
    content=await file.read()
    new_file=FileModel(filename=file.filename,content=content)
    db.add(new_file)
    db.commit()
    db.refresh(new_file)

    try:
        text=content.decode("utf-8")[:200]
    except Exception:
        text="Cannot read content"

    return {
    "message": new_file.filename,
    "file_id": new_file.id
}

@router.post("/csvUpload",response_model=CSVUploadResponse)
async def CSVUpload(s:UploadFile=File(...),db:Session=Depends(get_db)):
    if not s.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files allowed")
    content=await s.read()
    df=pd.read_csv(io.StringIO(content.decode("utf-8")))
    for _,row in df.iterrows():
        record = CSVData(
            name=row["name"],
            age=int(row["age"]),
            city=row["city"]
        )
        db.add(record)
    db.commit()
    return {
        "message": "CSV data inserted successfully",
        "rows_inserted": len(df)
    } 


