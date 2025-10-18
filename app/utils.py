from PIL import Image
from PyPDF2 import PdfReader
import io, os

def resize_image(file_path, size=(200, 200)):
    image = Image.open(file_path)
    image = image.resize(size)

    output_path = file_path.replace("uploads", "processed")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    image.save(output_path, format="JPEG")

    return output_path

def extract_text_from_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""

    output_path = file_path.replace("uploads", "processed") + ".txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)

    return output_path





# from PIL import Image
# from PyPDF2 import PdfReader
# import io, os

# def resize_image(file_bytes, size=(200, 200)):
#     image = Image.open(io.BytesIO(file_bytes))
#     image = image.resize(size)
#     output = io.BytesIO()
#     image.save(output, format="JPEG")
#     return output.getvalue()

# def extract_text_from_pdf(file_bytes):
#     reader = PdfReader(io.BytesIO(file_bytes))
#     text = ""
#     for page in reader.pages:
#         text += page.extract_text() or ""
#     return text
