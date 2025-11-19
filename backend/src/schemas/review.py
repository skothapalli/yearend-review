from pydantic import BaseModel

class ReviewIn(BaseModel):
    feedback: str

class ReviewOut(BaseModel):
    id: int
    user_id: int
    feedback: str