"""
Mirrorwebs Web API — Pydantic Schemas.
"""

from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime


# ==========================================
# ContactSubmission
# ==========================================

class ContactSubmissionBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    subject: str
    message: str


class ContactSubmissionCreate(ContactSubmissionBase):
    pass


class ContactSubmissionResponse(ContactSubmissionBase):
    id: int
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
