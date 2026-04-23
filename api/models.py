from sqlalchemy import Column, Integer, String, TIMESTAMP
from db import Base

class RegressionData(Base):
    __tablename__ = "regression"
    id = Column(Integer,primary_key = True, index = True)
    input_x = Column(String(255))
    target_y = Column(String(255))
    prediction = Column(String(255), nullable= True)
    datetime = Column(TIMESTAMP)