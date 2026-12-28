import base64
import io
import json

import numpy as np
import onnxruntime as ort
from PIL import Image, UnidentifiedImageError

from prepare_image import prepare

food = ort.InferenceSession("food.onnx")
gan = ort.InferenceSession("gan.onnx")
with open("classes.txt") as f:
    CLASSES = f.read().split()


def handler(event, context):
    if event["rawPath"] == "/classify":
        return classify(event)
    if event["rawPath"] == "/generate":
        return generate()
    return {"statusCode": 404}


def classify(event):
    try:
        photo = Image.open(io.BytesIO(base64.b64decode(event.get("body", ""))))
        pixels = prepare(photo)
    except (UnidentifiedImageError, Image.DecompressionBombError, OSError, ValueError):
        return {"statusCode": 400, "body": "Send a valid image."}
    scores = food.run(None, {"image": pixels})[0][0]
    odds = np.exp(scores - scores.max())
    odds /= odds.sum()
    top = np.argsort(-odds)[:3]
    return json_response([{"name": CLASSES[i], "score": float(odds[i])} for i in top])


def generate():
    noise = np.random.randn(16, 100, 1, 1).astype(np.float32)
    images = gan.run(None, {"noise": noise})[0]
    grid = images.reshape(4, 4, 3, 64, 64).transpose(0, 3, 1, 4, 2).reshape(256, 256, 3)
    out = io.BytesIO()
    Image.fromarray(((grid + 1) * 127.5).astype(np.uint8)).save(out, "PNG")
    return json_response({"png": base64.b64encode(out.getvalue()).decode()})


def json_response(data):
    return {"statusCode": 200, "headers": {"Content-Type": "application/json"}, "body": json.dumps(data)}
