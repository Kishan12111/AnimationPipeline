import json
from PIL import Image
import os

def parser(image_path):
    Img = Image.open(image_path)
    w, h = Img.size
    data = {
        "width": w,
        "height": h,
         "Panels" :[
            {"id": 0, "bbox": [0, 0, w//2, h]},
            {"id": 1, "bbox": [w//2, 0, w, h]}
        ]

    }
    return data

if __name__ =="__main__":
    for img in os.listdir("data/extracted/"):
        parsed = parser(os.path.join("data/extracted/", img))
        print(parsed)