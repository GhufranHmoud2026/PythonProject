from fastapi import FastAPI
from _collections_abc import AsyncGenerator #ربط الداتا
from contextlib import  asynccontextmanager

import app.models
from app.core.db import Base, engine
from app.api.tasks import router as tasks_router #يستورد Router ويعطيه اسم مستعار task_router

@asynccontextmanager
async def lifespan(app:FastAPI)->AsyncGenerator[None,None]: # تنفذ بنفس الوقت
    Base.metadata.create_all(bind=engine)
    yield
    engine.dispose()


app=FastAPI( # انشاء تطبيق الرئيسي ووضعه ضمن المتغير app
    title="Task Managment API",# اسم المشروع الظاهر على swagger
    version= "1.0.0", # اصدار المشروع
    lifespan=lifespan, #ادارة العمليات عند تشغيل واغلاق التطبيق

)

app.include_router(tasks_router) # يربط جميع العمليات الموجودة داخل ال Routerبالتطبيق الرئيسي بدونه لا تظهر عملية Tasks في Swagger

@app.get("/health",tags=["System"])
def health_check()->dict[str,str]:
    return {"status":"ok"}

@app.get("/test",tags=["Test"])
def test():
    return {"test":"test is Ok"}