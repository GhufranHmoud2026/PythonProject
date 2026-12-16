from sqlalchemy import select
from sqlalchemy.orm import Session


from app.models.task import Task

class TaskRepository:
    def __init__(self,db:Session)->None:
        self._db = db

    def get_all(self)-> list[Task]:
        stmt = select(Task).order_by(Task.id)
        return list(self._db.scalars(stmt).all())

    def get_by_title_ci(self,title:str)->Task|None:
        stmt = select(Task).where(Task.title.ilike(title))
        return self._db.scalar(stmt)

    def add(self,title:str)->Task:
        task = Task(title= title,comleted= False)
        self._db.add(task)
        self._db.commit() #لتاكيد على تخزين ال task
        self._db.refresh(task)
        return task

