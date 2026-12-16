from pydantic import BaseModel,ConfigDict,Field #تحقق من صحة البيانات باستخدام pydantic


class TaskCreate(BaseModel): #بياانات تدخل عند انشاء taskجديدة
    title:str = Field(...,min_length=3,max_length=100)

class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id:int
    title:str
    completed:bool


