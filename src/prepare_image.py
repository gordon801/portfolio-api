import numpy as np
from PIL import Image, ImageOps

RESIZE = 232
CROP = 224
MEAN = np.array([0.485, 0.456, 0.406], np.float32)
STD = np.array([0.229, 0.224, 0.225], np.float32)


def prepare(photo):
    """Turn a photo into the 1 x 3 x 224 x 224 input of food.onnx."""
    photo = ImageOps.exif_transpose(photo).convert("RGB")
    width, height = photo.size
    if width <= height:
        size = (RESIZE, int(RESIZE * height / width))
    else:
        size = (int(RESIZE * width / height), RESIZE)
    photo = photo.resize(size, Image.BILINEAR)
    left = round((size[0] - CROP) / 2)
    top = round((size[1] - CROP) / 2)
    pixels = np.asarray(photo.crop((left, top, left + CROP, top + CROP)), np.float32) / 255
    return ((pixels - MEAN) / STD).transpose(2, 0, 1)[None]
