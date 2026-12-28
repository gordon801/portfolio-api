import base64
import io
import json
from pathlib import Path

from PIL import Image

from app import handler


def classify(body):
    return handler({"rawPath": "/classify", "body": body, "isBase64Encoded": True}, None)


def test_classify_names_the_food_in_a_photo():
    photo = Path(__file__).with_name("hamburger.jpg").read_bytes()
    response = classify(base64.b64encode(photo).decode())
    assert response["statusCode"] == 200
    predictions = json.loads(response["body"])
    assert predictions[0]["name"] == "hamburger"
    scores = [prediction["score"] for prediction in predictions]
    assert len(scores) == 3
    assert scores == sorted(scores, reverse=True)
    assert 0 < sum(scores) <= 1.0001


def test_classify_rejects_a_body_that_is_not_an_image():
    assert classify(base64.b64encode(b"not an image").decode())["statusCode"] == 400


def test_classify_rejects_a_request_without_a_body():
    assert handler({"rawPath": "/classify"}, None)["statusCode"] == 400


def test_generate_returns_a_grid_of_different_paintings():
    response = handler({"rawPath": "/generate"}, None)
    assert response["statusCode"] == 200
    grid = Image.open(io.BytesIO(base64.b64decode(json.loads(response["body"])["png"])))
    assert grid.format == "PNG"
    assert grid.size == (256, 256)
    paintings = {
        grid.crop((x, y, x + 64, y + 64)).tobytes()
        for x in range(0, 256, 64)
        for y in range(0, 256, 64)
    }
    assert len(paintings) == 16


def test_unknown_path_is_not_found():
    assert handler({"rawPath": "/"}, None)["statusCode"] == 404
