import mss
import numpy as np
import cv2

def capture_minimap():
    with mss.mss() as sct:
        # Define the mini-map region (example coordinates)
        monitor = {"top": 50, "left": 1000, "width": 300, "height": 300}
        img = np.array(sct.grab(monitor))
        # Convert to BGR for OpenCV
        frame = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        return frame
    
import google.generativeai as genai

genai.configure(api_key="YOUR_GEMINI_API_KEY")
model = genai.GenerativeModel('gemini-1.5-flash')

def get_tactical_advice(image_path, audio_path):
    # Upload files to the API
    map_file = genai.upload_file(path=image_path)
    audio_file = genai.upload_file(path=audio_path)
    
    prompt = """
    You are a Pro BGMI Coach. Analyze this mini-map and the last 5 seconds of audio.
    1. Identify enemy gunfire direction from audio.
    2. Correlate with the terrain on the map.
    3. Predict if the enemy is rotating to the bridge or the hills.
    4. Give a 1-sentence tactical whisper.
    """
    
    response = model.generate_content([prompt, map_file, audio_file])
    return response.text