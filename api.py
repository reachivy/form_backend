import os
import django
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from formapp.models import FormData

app = FastAPI()

class FormDataSchema(BaseModel):
    name: str
    email: str
    message: str

@app.post("/submit-form/")
def submit_form(data: FormDataSchema):
    form_entry = FormData.objects.create(
        name=data.name,
        email=data.email,
        message=data.message
    )
    return {"id": form_entry.id, "status": "saved"}

@app.get("/form-entries/", response_model=List[FormDataSchema])
def get_form_entries():
    entries = FormData.objects.all()
    return [{"name": e.name, "email": e.email, "message": e.message} for e in entries]
