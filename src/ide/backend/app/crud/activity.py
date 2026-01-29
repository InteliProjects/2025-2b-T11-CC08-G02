from typing import List
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.activity import Activity
from app.schemas.activity import ActivityCreate, ActivityUpdate


class CRUDActivity(CRUDBase[Activity, ActivityCreate, ActivityUpdate]):
    """CRUD operations for Activity model"""

    def get_by_patient(
        self, db: Session, *, patient_id: int, skip: int = 0, limit: int = 100
    ) -> List[Activity]:
        """Get activities by patient ID, ordered by id descending"""
        return (
            db.query(Activity)
            .filter(Activity.patient_id == patient_id)
            .order_by(Activity.id.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_by_therapist(
        self, db: Session, *, therapist_id: int, skip: int = 0, limit: int = 100
    ) -> List[Activity]:
        """Get activities by therapist ID, ordered by id descending"""
        return (
            db.query(Activity)
            .filter(Activity.therapist_id == therapist_id)
            .order_by(Activity.id.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_by_status(
        self, db: Session, *, status: str, skip: int = 0, limit: int = 100
    ) -> List[Activity]:
        """Get activities by status, ordered by id descending"""
        return (
            db.query(Activity)
            .filter(Activity.status == status)
            .order_by(Activity.id.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_by_type(
        self, db: Session, *, activity_type: str, skip: int = 0, limit: int = 100
    ) -> List[Activity]:
        """Get activities by type, ordered by id descending"""
        return (
            db.query(Activity)
            .filter(Activity.type == activity_type)
            .order_by(Activity.id.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )


activity_crud = CRUDActivity(Activity)
