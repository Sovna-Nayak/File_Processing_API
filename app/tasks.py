from .celery_app import celery
from .utils import resize_image, extract_text_from_pdf

@celery.task
def process_image(file_path):
    return resize_image(file_path)

@celery.task
def process_pdf(file_path):
    return extract_text_from_pdf(file_path)
