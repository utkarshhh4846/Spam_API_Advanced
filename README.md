#Spam Detection API

A simple **Spam Detection API** built with **FastAPI** and **scikit-learn**.
This API can detect whether a message is spam or not using a trained **Naive Bayes model**.

---

##Features
~Train a Naive Bayes model to detect spam messages
~Preprocess messages with a modular 'utils.py'
~Serve predictions in real-time via FastAPI '/predict' endpoint
~Swagger UI for testing API requests easily
~Fully modular: 'train.py','model_loader.py','main.py','utils.py'

---

##Folder Structure
Spam_API_Advanced
|app
  |----main.py               #FastAPI
  |----model_loader.py       #Load model.pkl
  |----schemas.py 
  |----utils.py              #Preprocessing functions
|data
  |----spam.csv              #Data
|README.md
|requirements.txt
|train.py                    #Train model and save model


##Installation

1.Clone the repository
git clone<https://www.github.com/utkarshhh4846/Spam_Detection_API>
cd Spam_API_Advanced

2.Create virtual environment:
python -m venv venv

3.Activate virtual environment
~Windows: venv\Scripts\activate
~Linux/Mac: source/venv/bin/activate

4.Install dependencies:
pip install -r requirements.txt

##Training the Model
~Run **train.py** to train the Naive Bayes model and save model.pkl:

     python train.py

~Output:
    Model saved successfully at model/model.pkl


##Running the API
Start the FastAPI server:

   python -m uvicorn app.main:app --reload

 ~Open Swagger UI: http://127.0.0.1:8000/docs
 ~Open Redoc: http://127.0.0.1:8000/redoc

##API Usage
POST /predict
  ~Request body
     {
        "message":"Your text here"
     }

  ~Example Responese
    {
        "message":"Win a free iPhone now!",
        "spam":True
    }

##Sample Test Messages

~Spam:
  *"Congratulations! You won a free gift card."
  *"Win money now! Limited offer!"

~Normal:
  *"Hey, are we meeting Tomorrow?"
  *"Please send me the notes."  

##Optional: Preprocessing
  All text preprocessing (lowecasing,removing special characters,stopwords) is handled in **utils.py**:

     from utils import clean_text
     text_clean=clean_text("Win money now!")

##License
  This project is open source -- feel free to use or modify for your own projects.


##Author 
  Utkarsh Singh
  ~LinkedIN: @Utkarsh_Singh
  ~GitHub: utkarshhh4846

---