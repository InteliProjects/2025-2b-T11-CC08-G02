from typing import List
from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, desc

from app.crud import patient_crud, activity_crud, result_crud
from app.core.deps import get_current_user
from app.models.user import User
from app.models.result import Result
from app.models.activity import Activity
from config.database import get_db

router = APIRouter()


@router.get(
    "/stats",
    summary="Get dashboard statistics",
    description="Retrieve general statistics for dashboard (authenticated users)"
)
def get_dashboard_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get general dashboard statistics:
    - Total number of patients
    - Total number of activities
    - Total number of sessions (results)
    - Average success rate
    """
    total_patients = patient_crud.get_count(db)
    total_activities = activity_crud.get_count(db)
    total_sessions = result_crud.get_count(db)
    
    # Calculate average success rate based on status
    success_count = db.query(Result).filter(Result.status == 'success').count()
    average_success_rate = round((success_count / total_sessions * 100), 1) if total_sessions > 0 else 0.0
    
    return {
        "totalPatients": total_patients,
        "totalActivities": total_activities,
        "totalSessions": total_sessions,
        "averageSuccessRate": average_success_rate
    }


@router.get(
    "/recent-results",
    summary="Get recent results",
    description="Retrieve most recent activity results (authenticated users)"
)
def get_recent_results(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    limit: int = Query(5, ge=1, le=20, description="Number of results to return")
):
    """
    Get most recent activity results with patient and activity information
    """
    results = db.query(Result).order_by(desc(Result.created_at)).limit(limit).all()
    
    # Map status to score percentage
    status_to_score = {
        'success': 100,
        'partial': 70,
        'failed': 30
    }
    
    recent_results = []
    for result in results:
        # Get activity info
        activity = activity_crud.get(db, id=result.activity_id)
        
        if activity:
            # Get patient through activity
            patient = patient_crud.get(db, id=activity.patient_id)
            
            if patient:
                recent_results.append({
                    "id": f"R-{str(result.id).zfill(4)}",
                    "patient": patient.username,
                    "activity": activity.type,
                    "date": result.created_at.strftime("%Y-%m-%d"),
                    "score": status_to_score.get(result.status, 0)
                })
    
    return recent_results


@router.get(
    "/sessions-timeline",
    summary="Get sessions timeline",
    description="Retrieve sessions count over time for chart (authenticated users)"
)
def get_sessions_timeline(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    days: int = Query(30, ge=7, le=90, description="Number of days to include")
):
    """
    Get count of sessions per day for the specified number of days
    """
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    
    # Query results grouped by date
    sessions_by_date = db.query(
        func.date(Result.created_at).label('date'),
        func.count(Result.id).label('count')
    ).filter(
        Result.created_at >= start_date
    ).group_by(
        func.date(Result.created_at)
    ).order_by(
        'date'
    ).all()
    
    # Format data for chart
    timeline_data = []
    for date, count in sessions_by_date:
        timeline_data.append({
            "date": date.strftime("%Y-%m-%d"),
            "sessions": count
        })
    
    return timeline_data


@router.get(
    "/top-activities",
    summary="Get top activities",
    description="Retrieve most used activities by execution count (authenticated users)"
)
def get_top_activities(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    limit: int = Query(5, ge=1, le=10, description="Number of activities to return")
):
    """
    Get activities ordered by number of executions (results)
    """
    # Query activities with result counts
    top_activities = db.query(
        Activity.id,
        Activity.type,
        func.count(Result.id).label('executions')
    ).join(
        Result, Result.activity_id == Activity.id
    ).group_by(
        Activity.id, Activity.type
    ).order_by(
        desc('executions')
    ).limit(limit).all()
    
    # Format data for chart
    activities_data = []
    for activity_id, activity_type, executions in top_activities:
        activities_data.append({
            "name": activity_type,
            "executions": executions
        })
    
    return activities_data



