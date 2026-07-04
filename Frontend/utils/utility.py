import requests
import os
from dotenv import load_dotenv

script_dir = os.path.dirname(os.path.abspath(__file__))
load_dotenv(dotenv_path=os.path.join(script_dir, "..", "dev.env"))

backend = os.getenv("backend_url")

def hit_backend(news_text):
    response = requests.post(backend + "/predict", json={"text": news_text})
    return response