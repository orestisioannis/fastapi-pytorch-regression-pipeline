from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session 
from db import get_db, engine, Base 
import models, schema, services 

app = FastAPI()

@app.get('/')
async def root():
    return {'Message': 'This is the inital commit :)'} 

@app.post("/sync")
async def sync_data(db:Session = Depends(get_db)):
    data = services.fetch_hf_data()
    for row in data: 
        new_row = models.RegressionData(input_x = row['x'], target_y = row['y'])
        db.add(new_row)
    db.commit()
    return {"status": "success", "rows_added": len(data)}


@app.get("/predict/{item_id}", response_model = schema.PredictionResponse)
async def get_prediction(item_id: int, db:Session = Depends(get_db)):
    record = db.query(models.RegressionData).filter(models.RegressionData.id == item_id).first()
    if not record:
        raise HTTPException(status_code = 404, details = "Not found")
    
    pred = services.run_inference(record.input_x)

    record.prediction = pred
    db.commit()
    db.refresh(record)

    return record