import os
from agents.prediction_agent import PredictionAgent
from agents.data_agent import DataAgent
from huggingface_hub import HfApi

# Set token

HF_TOKEN = os.getenv("HF_TOKEN")

# Create the repo if it doesn't exist
api = HfApi()
repo_id = "Karthiban55/Stock_Predictor"
try:
    api.create_repo(repo_id=repo_id, private=False)
    print(f"Created repo {repo_id}")
except Exception as e:
    print(f"Repo {repo_id} already exists or error: {e}")

# Create agents
data_agent = DataAgent()
prediction_agent = PredictionAgent()

# Get some data (e.g., for AAPL)
ticker = "AAPL"
data = data_agent.run(ticker, period="1y")
if data is not None:
    print("Training and uploading model...")
    prediction = prediction_agent.run(data)
    print(f"Prediction: {prediction}")
    print("Model should be uploaded to HF if trained.")
else:
    print("Failed to get data.")