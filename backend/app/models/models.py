"""
Mirrorwebs Web API — Database Models.
"""

from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from app.core.database import Base


class ContactSubmission(Base):
    """Stores client contact form messages."""
    __tablename__ = "contact_submissions"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False)
    subject = Column(String(255), nullable=False)
    message = Column(Text, nullable=False)
    status = Column(String(50), default="unread", nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
