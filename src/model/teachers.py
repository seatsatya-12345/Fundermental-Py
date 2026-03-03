from pydantic import BaseModel, Field, EmailStr
from datetime import datetime

class TeacherRequest(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=40)
    last_name: str = Field(..., min_length=1, max_length=40)
    email: EmailStr

class TeacherResponse(BaseModel):
    id: str
    first_name: str
    last_name: str
    photo: str | None
    email: EmailStr
    created_at: datetime
    updated_at: datetime

def teacher_res(doc: dict) -> TeacherResponse:
    return TeacherResponse(
        id=str(doc["_id"]),
        first_name=doc["first_name"],
        last_name=doc["last_name"],
        photo=doc.get("photo"),
        email=doc["email"],
        created_at=doc["created_at"],
        updated_at=doc["updated_at"],
    )
