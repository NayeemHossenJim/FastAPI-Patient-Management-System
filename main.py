from fastapi import FastAPI, Path, HTTPException,Query
from typing import Annotated,Literal,Optional
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field,computed_field
import json
app = FastAPI()

class Patient(BaseModel):
        id: Annotated[str, Field(..., description='ID of the patient', examples=['P001'])]
        name: Annotated[str, Field(..., description='Name of the patient')]
        city: Annotated[str, Field(..., description='City where the patient is living')]
        age: Annotated[int, Field(..., gt=0, lt=120, description='Age of the patient')]
        gender: Annotated[Literal['male', 'female', 'others'], Field(..., description='Gender of the patient')]
        height: Annotated[float, Field(..., gt=0, description='Height of the patient in meters')]
        weight: Annotated[float, Field(..., gt=0, description='Weight of the patient in kilograms')]

        @computed_field
        @property
        def bmi(self) -> float:
            bmi = round(self.weight/(self.height**2),2)
            return bmi
        
        @computed_field
        @property
        def verdict(self) -> str:
            if self.bmi < 18.5:
                return "Underweight"
            elif 18.5 <= self.bmi < 24.9:
                return "Normal weight"
            elif 25 <= self.bmi < 29.9:
                return "Overweight"
            else:
                return "Obesity"

class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None, gt=0)]
    gender: Annotated[Optional[Literal['male', 'female']], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None, gt=0)]
    weight: Annotated[Optional[float], Field(default=None, gt=0)]

def Load_Data():
    with open("patients.json", "r") as file:
        data = json.load(file)
    return data

def save_data(data):
    with open("patients.json", "w") as file:
        json.dump(data, file)

@app.get("/")
def read_root():
    return {"Hello": "Bangalore House List"}

@app.get("/view")
def view_route():
    return Load_Data()

@app.get("/patient/{patient_id}")
def view_patient(patient_id: str = Path(..., description="The ID of the patient to view",example="P001")):
    data = Load_Data()
    if patient_id in data:
        return data[patient_id]
    else:
        raise HTTPException(status_code=404, detail="Patient not found")
    
@app.get("/sort")
def sort_patients(sort_by: str = Query(..., description="Sorted by height weight bmi"), order: str = Query("asc", description="Sort order: asc or desc")):
    data = Load_Data()
    if sort_by not in ["height", "weight", "bmi"]:
        raise HTTPException(status_code=400, detail="Invalid sort field")
    if order not in ["asc", "desc"]:
        raise HTTPException(status_code=400, detail="Invalid sort order")
    sort_order = True if order=='desc' else False
    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=sort_order)
    return sorted_data

@app.post('/create')
def create_patient(patient: Patient):
    data = Load_Data()
    if patient.id in data:
        raise HTTPException(status_code=400, detail='Patient already exists')
    data[patient.id] = patient.model_dump(exclude=['id'])       
    save_data(data)
    return JSONResponse(status_code=201, content={'message':'patient created successfully'})

@app.put('/edit/{patient_id}')
def update_patient(patient_id: str, patient_update: PatientUpdate):
    data = Load_Data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient not found')
    existing_patient_info = data[patient_id]
    updated_patient_info = patient_update.model_dump(exclude_unset=True)
    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value
    existing_patient_info['id'] = patient_id
    patient_pydandic_obj = Patient(**existing_patient_info)
    existing_patient_info = patient_pydandic_obj.model_dump(exclude='id')
    data[patient_id] = existing_patient_info
    save_data(data)
    return JSONResponse(status_code=200, content={'message':'patient updated'})

@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):
    data = Load_Data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient not found')
    del data[patient_id]
    save_data(data)
    return JSONResponse(status_code=200, content={'message':'patient deleted'})