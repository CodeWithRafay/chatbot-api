import easyocr
import numpy as np
from PIL import Image

reader = easyocr.Reader(['en'])

def extract_text_from_image(file):
    image = Image.open(file.file)
    image_np = np.array(image)

    results = reader.readtext(image_np)
    text = " ".join([res[1] for res in results])

    return text