from collections.abc import Generator

from sqlalchemy import create_engine # استيراد المحرك الاتصال مع قاعدة البيانات
from sqlalchemy.orm import DeclarativeBase,Session,sessionmaker

from app.core.config import settings #يسنورد الكائن الذي انشاناه

engine = create_engine( #المحرك مسؤول عن ادارة الاتصالات بين تطبيق البايثون وقاعدة البيانات
    settings.DATABASE_URL, # انشاء محرك URL
    pool_pre_ping=True, #للتحقق من الاتصال

)

Sessionlocal = sessionmaker(
    bind=engine, # ربط الجلسة ب المحرك
    autoflush=False, # تحذف تلقائبا
    autocommit=False # تثبت تلقائيا
)

class Base(DeclarativeBase):
    pass

def get_db()-> Generator[Session,None,None]:
    db=Sessionlocal()
    try: #توليد الاتصال واغلاقه
        yield db
    finally: #للتاكد من اغلاق الاتصال
        db.close()