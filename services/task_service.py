from app.models.task import Task
from app.repositories.task_repo import TaskRepository

class DuplicateTaskError(ValueError):
     '''when a dublicate name of a task is found'''

class TaskService:
    def __init__(self,repo:TaskRepository)->None:
        self._repo = repo


    def list_tasks(self)->list[Task]:
        return self._repo.get_all()

    def create_task(self,title:str)->Task:
        cleaned = title.strip()
        if not cleaned:
            raise ValueError("title can not be empty")
        if self._repo.get_by_title_ci(cleaned) is not None:
            raise DuplicateTaskError ("there is another task with the same title ")
        return self._repo.add(cleaned)
