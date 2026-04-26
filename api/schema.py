from pydantic import BaseModel 
from typing import Optional 

class PredictionResponse(BaseModel):
    id:int
    input_x: float
    prediction:Optional[float]
    target_y: float

    class Config:
        from_attributes = True 
        