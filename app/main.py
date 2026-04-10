from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
	return {"message" : "FastAPI in working"}


@app.get("/predict")
def predict():
	return {"prediction" : 42}




