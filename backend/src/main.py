from fastapi import FastAPI
import joblib
from utils.utils import preprocess_text
from schemes.request import ModelInput
from schemes.response import ModelOutput

ModelInput 
app = FastAPI()

label_encoder = joblib.load("/Users/blunatics/Desktop/ML:AI/Ml Project/backend/src/models/label_encoder.pkl")
pipeline = joblib.load("/Users/blunatics/Desktop/ML:AI/Ml Project/backend/src/models/knn_model.pkl")


@app.get("/")
async def root():
    return {"status": "API is running"}

@app.post("/predict" , response_model=ModelOutput)
async def predict(data: ModelInput):
    output = data.text
    print(f"Received text: {output}")

    cleaned_text = preprocess_text(data.text)

    #predict category
    prediction_output = pipeline.predict([cleaned_text])[0]
    print(f"Predicted category: {prediction_output}")

    prediction_label = label_encoder.inverse_transform([prediction_output])[0]
    print(f"Predicted label: {prediction_label}")

    return ModelOutput(Category=prediction_label)



if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)