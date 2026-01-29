from typing import List
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.result import Result
from app.schemas.result import ResultCreate, ResultUpdate


class CRUDResult(CRUDBase[Result, ResultCreate, ResultUpdate]):
    """CRUD operations for Result model"""

    def get_by_activity(
        self, db: Session, *, activity_id: int, skip: int = 0, limit: int = 100
    ) -> List[Result]:
        """Get results by activity ID, ordered by id descending"""
        return (
            db.query(Result)
            .filter(Result.activity_id == activity_id)
            .order_by(Result.id.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_by_status(
        self, db: Session, *, status: str, skip: int = 0, limit: int = 100
    ) -> List[Result]:
        """Get results by status, ordered by id descending"""
        return (
            db.query(Result)
            .filter(Result.status == status)
            .order_by(Result.id.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_by_strength(
        self, db: Session, *, strength: str, skip: int = 0, limit: int = 100
    ) -> List[Result]:
        """Get results by strength level, ordered by id descending"""
        return (
            db.query(Result)
            .filter(Result.strength == strength)
            .order_by(Result.id.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )


result_crud = CRUDResult(Result)
