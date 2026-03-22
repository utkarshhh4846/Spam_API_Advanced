from fastapi import FastAPI,HTTPException
from app.schemas import MessageRequest,PredictionResponse
from app.model_loader import model,vectorizer
from fastapi.middleware.cors import CORSMiddleware
import logging

app=FastAPI(
    title="Spam Detection API",
    description="send a message, get prediction if it is spam or not",
    version="1.0.0"
)

#Logging
logging.basicConfig(level=logging.INFO)
logger=logging.getLogger(__name__)



#Allow CORS for frontend apps (optional)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def home():
    return {"message":"Spam detection API is running"}

@app.post("/predict",response_model=PredictionResponse)
def predict(data:MessageRequest):
    try:
        text=data.message
        transformed=vectorizer.transform([text])
        prediction=model.predict(transformed)[0]
        logger.info(f"prediction for'{text}':{prediction}")
        return PredictionResponse(message=text,spam=bool(prediction))
    except Exception as e:
        logger.error(f"Prediction error:{e}")
        raise HTTPException(status_code=500,detail="Prediction Failed")
    
