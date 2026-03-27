from flask import Flask, request
from flask_cors import CORS
import random
import os

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/test-post", methods=["POST"])
def test_post():
    if "image" not in request.files:
        return "No image was sent", 400

    data = request.files["image"]

    if data.filename == "":
        return "Empty file name", 400

    save_path = os.path.join(UPLOAD_FOLDER, data.filename)
    data.save(save_path)

    print("===== IMAGE RECEIVED =====")
    print("Filename:", data.filename)
    print("Content-Type:", data.content_type)
    print("Saved to:", save_path)

    with open(save_path, "rb") as f:
        content = f.read(1000)

    print("First 1000 bytes:", content)
    print("==========================")

    return f"success: {data.filename}"


@app.route("/random", methods=["GET"])
def random_route():
    return str(random.randint(0, 100))


if __name__ == "__main__":
    app.run(debug=True)