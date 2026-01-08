from fastapi import FastAPI
import json
app = FastAPI()

def load_Data():
    with open("patients.json", 'r') as f:
        data = json.load(f)
    return data

@app.get('/')
def view():
    data = load_Data()
    return data 

@app.get('/patient/{patient_id}')
def view_patient(patient_id: str):
    data = load_Data()
    if patient_id in data:
        return data[patient_id]
    else:
        return "patient not found "