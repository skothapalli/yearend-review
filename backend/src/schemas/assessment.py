from pydantic import BaseModel

class AssessmentIn(BaseModel):
    achievements: str
    challenges: str

class AssessmentOut(BaseModel):
    id: int
    user_id: int
    achievements: str
    challenges: str