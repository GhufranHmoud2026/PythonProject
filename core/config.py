from pydantic_settings import BaseSettings,SettingsConfigDict #من مكتبة متخصصة في ادارة اعدادات التطبيقات استيراد كلاس يوفر امكانية قراءة الاعدادات والتحقق من انواع البيانات ووتابع يستخدم لتحديد كيفية قراءة الاعدادت والتعامل معها

class Settings(BaseSettings):
    App_ENV:str = "development" #تحديد بيئة التطبيق
    DATABASE_URL:str

    model_config = SettingsConfigDict( # اسم خاص تستخدمه مكتبة لتحديد طريقة عمل الكلاس pydantic
        env_file="app/.env",
        env_file_encoding="utf-8",
        extra="ignore", #تجاهل المتغيرات الاضافية
    )

settings=Settings()