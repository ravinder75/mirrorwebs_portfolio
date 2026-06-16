"""
Mirrorwebs Web API — Routers and Endpoints.
"""

from fastapi import APIRouter, Depends, BackgroundTasks, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.models import ContactSubmission
from app.schemas.schemas import ContactSubmissionCreate, ContactSubmissionResponse
from app.core.email import send_contact_email

router = APIRouter(prefix="/api")


@router.post("/contact", response_model=ContactSubmissionResponse, status_code=status.HTTP_201_CREATED)
def submit_contact_form(
    submission: ContactSubmissionCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """
    Submit a contact form from the website.
    Saves message details to the database and sends email notification to the company.
    """
    db_sub = ContactSubmission(**submission.model_dump())
    db.add(db_sub)
    db.commit()
    db.refresh(db_sub)
    
    # Trigger email notification to run in the background
    background_tasks.add_task(
        send_contact_email,
        db_sub.first_name,
        db_sub.last_name,
        db_sub.email,
        db_sub.subject,
        db_sub.message
    )
    
    return db_sub
