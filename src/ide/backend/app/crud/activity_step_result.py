from typing import List
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.activity_step_result import ActivityStepResult
from app.schemas.activity_step_result import ActivityStepResultCreate, ActivityStepResultUpdate


class CRUDActivityStepResult(CRUDBase[ActivityStepResult, ActivityStepResultCreate, ActivityStepResultUpdate]):
    """CRUD operations for ActivityStepResult model"""

    def get_by_result(
        self, db: Session, *, result_id: int, skip: int = 0, limit: int = 100
    ) -> List[ActivityStepResult]:
        """Get all step results for a specific result"""
        return (
            db.query(ActivityStepResult)
            .filter(ActivityStepResult.result_id == result_id)
            .order_by(ActivityStepResult.step_index)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_by_status(
        self, db: Session, *, status: str, skip: int = 0, limit: int = 100
    ) -> List[ActivityStepResult]:
        """Get step results by status"""
        return (
            db.query(ActivityStepResult)
            .filter(ActivityStepResult.status == status)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_by_step_type(
        self, db: Session, *, step_type: str, skip: int = 0, limit: int = 100
    ) -> List[ActivityStepResult]:
        """Get step results by step type"""
        return (
            db.query(ActivityStepResult)
            .filter(ActivityStepResult.step_type == step_type)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def create_multiple(
        self, db: Session, *, result_id: int, step_results: List[ActivityStepResultCreate]
    ) -> List[ActivityStepResult]:
        """Create multiple step results at once"""
        db_step_results = []
        for step_result in step_results:
            step_data = step_result.model_dump()
            step_data['result_id'] = result_id
            db_step_result = ActivityStepResult(**step_data)
            db.add(db_step_result)
            db_step_results.append(db_step_result)

        db.commit()
        for sr in db_step_results:
            db.refresh(sr)

        return db_step_results

    def delete_by_result(self, db: Session, *, result_id: int) -> int:
        """Delete all step results for a specific result"""
        deleted = (
            db.query(ActivityStepResult)
            .filter(ActivityStepResult.result_id == result_id)
            .delete()
        )
        db.commit()
        return deleted


activity_step_result_crud = CRUDActivityStepResult(ActivityStepResult)
