from typing import Optional
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.patient import Patient
from app.schemas.patient import PatientCreate, PatientUpdate


class CRUDPatient(CRUDBase[Patient, PatientCreate, PatientUpdate]):
    """CRUD operations for Patient model"""

    def get_by_username(self, db: Session, *, username: str) -> Optional[Patient]:
        """Get patient by username"""
        return db.query(Patient).filter(Patient.username == username).first()

    def get_by_clinic(self, db: Session, *, clinic: str, skip: int = 0, limit: int = 100):
        """Get patients by clinic, ordered by id descending"""
        return db.query(Patient).filter(Patient.clinic == clinic).order_by(Patient.id.desc()).offset(skip).limit(limit).all()


patient_crud = CRUDPatient(Patient)
