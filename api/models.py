from sqlalchemy import Column, Integer, String, TIMESTAMP, Float
from db import Base

class RegressionData(Base):
    __tablename__ = "regression"
    id = Column(Integer,primary_key = True, index = True)
    input_x = Column(Float)
    target_y = Column(Float)
    prediction = Column(String(255), nullable= True)
    datetime = Column(TIMESTAMP)