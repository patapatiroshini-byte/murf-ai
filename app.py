import requests
import base64
from flask import Flask, jsonify

app = Flask(__name__)

# Config
GUARDIAN_API_KEY = "YOUR_GUARDIAN_KEY"
MURF_API_KEY = "YOUR_MURF_KEY"
MURF_URL = "https://global.api.murf.ai/v1/speech/stream"

@app.route("/get-health-news", methods=["GET"])
def get_health_news():
    # 1. Fetch latest health news from The Guardian
    guardian_url = f"https://content.guardianapis.com/search?section=society&tag=tone/news&q=health&api-key={GUARDIAN_API_KEY}"
    news_res = requests.get(guardian_url).json()
    
    # Get the first article title
    headline = news_res['response']['results'][0]['webTitle']
    intro_text = f"Here is the latest health update: {headline}"

    # 2. Convert that headline to speech with Murf Falcon
    payload = {
        "text": intro_text,
        "voiceId": "en-US-marcus",
        "format": "MP3"
    }
    headers = {"api-key": MURF_API_KEY, "Content-Type": "application/json"}
    
    audio_res = requests.post(MURF_URL, json=payload, headers=headers)
    audio_b64 = base64.b64encode(audio_res.content).decode('utf-8')

    return jsonify({"headline": headline, "audio": audio_b64})