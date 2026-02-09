from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

import subprocess

def extract_audio_from_video(video_path):
    audio_path = video_path.rsplit(".", 1)[0] + ".wav"

    command = [
        "ffmpeg",
        "-i", video_path,
        "-vn",
        "-acodec", "pcm_s16le",
        "-ar", "44100",
        "-ac", "2",
        audio_path
    ]

    subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return audio_path

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return "LectureLift backend running"

@app.route("/upload", methods=["POST"])
def upload_file():
    if "audio" not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files["audio"]

    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    final_audio_path = file_path

    # If video, extract audio
    if file.filename.lower().endswith((".mp4", ".mov", ".avi", ".mkv")):
        final_audio_path = extract_audio_from_video(file_path)

    return jsonify({
        "message": "Lecture file processed successfully",
        "audio_file": os.path.basename(final_audio_path)
    })
        
if __name__ == "__main__":
    app.run(debug=True)