from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List
from models.task import Task
from models.user import User
from database import get_session
from auth import get_current_user

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.get("/", response_model=List[Task])
async def get_all_tasks(current_user: User = Depends(get_current_user), db: Session = Depends(get_session)):
    statement = select(Task).where(Task.username == current_user.username)
    return db.exec(statement).all()

@router.get("/{task_id}", response_model=Task)
async def get_task(task_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_session)):
    statement = select(Task).where(Task.id == task_id, Task.username == current_user.username)
    task = db.exec(statement).first()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found or not authorized")
    return task

@router.post("/", response_model=Task)
async def create_task(task: Task, current_user: User = Depends(get_current_user), db: Session = Depends(get_session)):
    task.username = current_user.username
    task.date = datetime.now(timezone.utc).isoformat()
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

@router.put("/{task_id}", response_model=Task)
async def update_task(task_id: str, updated_task: Task, current_user: User = Depends(get_current_user), db: Session = Depends(get_session)):
    statement = select(Task).where(Task.id == task_id, Task.username == current_user.username)
    task = db.exec(statement).first()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found or not authorized")
    if updated_task.username != current_user.username:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Cannot update task for another user")
    task.body = updated_task.body
    task.completed = updated_task.completed
    db.commit()
    db.refresh(task)
    return task

@router.delete("/{task_id}")
async def delete_task(task_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_session)):
    statement = select(Task).where(Task.id == task_id, Task.username == current_user.username)
    task = db.exec(statement).first()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found or not authorized")
    db.delete(task)
    db.commit()
    return {"detail": "Task deleted successfully"}