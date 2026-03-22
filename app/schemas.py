from pydantic import BaseModel

class MessageRequest(BaseModel):
    message:str

class PredictionResponse(BaseModel):
    message:str
    spam:bool