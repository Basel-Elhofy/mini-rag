from fastapi import FastAPI,APIRouter,Depends,UploadFile,status
from fastapi.responses import JSONResponse
import os
from helpers.config import get_settings,settings
from controllers import DataController
from controllers import ProjectController , ProcessController
from models import ResponseSignal
import aiofiles
from .schema.data import ProcessRequest
from pathlib import Path
data_router=APIRouter(
    prefix="/api/v1/data",
    tags=["api_v1,data"]
)


@data_router.post("/upload/{project_id}")
async def upload_data(
    project_id: str,
    file: UploadFile,
    app_settings: settings = Depends(get_settings)
):

    # Validate the file properties
    is_valid, result_signal = DataController().validate_upload_file(file=file)

    if not is_valid:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "signal": result_signal
            }
        )

    project_dir_path = ProjectController().get_project_path(project_id=project_id)
    file_path=os.path.join(project_dir_path,file.filename)
    async with aiofiles.open(file_path, 'wb') as f:
        while chunk := await file.read(app_settings.File_Default_Chunk_Size):
            await f.write(chunk)

    return JSONResponse(
        content={
            "signal": ResponseSignal.file_uploaded_success.value,
            "file_id":file.filename
            
        }
    )    
        

@data_router.get("/process/{project_id}")
async def process_endpoint(project_id:str,process_request:ProcessRequest):
    file_id=process_request.file_id
    chunk_size=process_request.chunk_size
    overlap_size=process_request.overlap_size
    
    process_controller=ProcessController(project_id=project_id)

    file_content=process_controller.get_file_content(file_id=file_id)

    file_chunks=process_controller.Process_file_content(
        file_content=file_content,chunck_size=chunk_size,overlap_size=overlap_size
    )

    if file_chunks is None or len(file_chunks) == 0:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "signal": ResponseSignal.PROCESSING_FAILED.value
                
            }
        )

    return file_chunks
    