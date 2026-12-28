import base64
import io
import json

import numpy as np
import onnxruntime as ort
from PIL import Image, UnidentifiedImageError

from prepare_image import prepare

food = ort.InferenceSession("food.onnx")
with open("classes.txt") as f:
    CLASSES = f.read().split()


def handler(event, context):
    if event["rawPath"] == "/classify":
        return classify(event)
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


def json_response(data):
    return {"statusCode": 200, "headers": {"Content-Type": "application/json"}, "body": json.dumps(data)}
