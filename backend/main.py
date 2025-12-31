from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from chat_engine import ChatEngine
from consent.consent_routes import router as consent_router
from doctor.doctor_routes import router as doctor_router
from habit.habit_routes import router as habit_router

app = FastAPI()
# Initialize database tables
Base.metadata.create_all(bind=engine)

# Initialize Chat Engine
chat_engine = ChatEngine()

# Pydantic model for chat input
class ChatInput(BaseModel):
    user_id: int
    message: str

@app.post("/chat")
def chat_endpoint(chat_input: ChatInput, db: Session = Depends(get_db)):
    """
    Endpoint to process user chat input and generate a response.
    """
    emotion, context, pattern, response = chat_engine.process_input(
        chat_input.user_id, chat_input.message, db
    )
    return {
        "emotion": emotion,
        "context": context,
        "pattern": pattern,
        "response": response
    }

# Include routers for consent, doctor, and habit modules
app.include_router(consent_router)
app.include_router(doctor_router)
app.include_router(habit_router)
