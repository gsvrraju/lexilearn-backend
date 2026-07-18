from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    HTTPException
)

from services.audio_service import AudioService


router = APIRouter(

    prefix="/audio",

    tags=["Audio"]

)

audio_service = AudioService()


@router.post("/upload")
async def upload_audio(

    user_id: str = Form(...),

    audio: UploadFile = File(...)

):

    try:

        audio_url = await audio_service.upload_audio(

            user_id,

            audio

        )

        return {

            "success": True,

            "audio_url": audio_url

        }

    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )