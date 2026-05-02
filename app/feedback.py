from fastapi import APIRouter
from pydantic import BaseModel
from .learning_buffer import save_learning_sample

router = APIRouter()

class FeedbackRequest(BaseModel):
    image: str
    correct_emotion: str

@router.post("/feedback")
def feedback(data: FeedbackRequest):
    save_learning_sample(data.image, data.correct_emotion)
    return {"status": "saved"}