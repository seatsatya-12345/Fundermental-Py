from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
from src.controller.teachers import teacher_router
import os
load_dotenv()

app_env = os.getenv('APP_ENV')
app = FastAPI(
    docs_url= "/API Teacher Management",
    title= "Teacher Information Management System",
    version= "1.1",
    description= "Welcome to Management System"
)
app.include_router(teacher_router)
