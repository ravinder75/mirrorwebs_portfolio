"""
Mirrorwebs Web API — Seeding script (placeholder).
"""

import logging
from sqlalchemy.orm import Session

logger = logging.getLogger(__name__)


def seed_all(db: Session, reset: bool = False):
    """Placeholder for database seeding."""
    logger.info("No master data seeding required for this simple configuration.")


if __name__ == "__main__":
    import sys
    from app.core.database import SessionLocal
    logging.basicConfig(level=logging.INFO)
    db_session = SessionLocal()
    try:
        reset_db = "--reset" in sys.argv
        seed_all(db_session, reset=reset_db)
    finally:
        db_session.close()
