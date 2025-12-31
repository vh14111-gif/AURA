from fastapi import APIRouter
from security.access_control import doctor_can_view
from analytics.emotion_summary import get_emotion_summary

router = APIRouter(prefix="/doctor", tags=["Doctor"])

@router.get("/emotion-summary/{doctor_id}/{user_id}")
def doctor_view_emotion(doctor_id: str, user_id: str):
    doctor_can_view(user_id, doctor_id)
    return get_emotion_summary(user_id)
