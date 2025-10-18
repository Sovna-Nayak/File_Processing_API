#File Upload and Processing API

Objective: Build an API that allows users to upload files and process them (e.g., image resizing, text extraction).

Features:

- User can upload files (images, PDFs, etc.)
- API can resize images, extract text from PDFs, etc.
- Use Celery for background task processing

Implementation Steps:

1. Set up FastAPI with file upload capabilities.
2. Use a library like Pillow for image processing or PyPDF2 for PDF processing.
3. Implement background task processing using Celery for file processing.

Deliverable: A REST API that allows file uploads and processing with background task processing.

This is the Project Structure -: File_Processing_API/
│
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI entry point
│   ├── tasks.py             # Celery tasks for background processing
│   ├── utils.py             # Helper functions (image resize, PDF text extraction)
│   ├── celery_app.py        # Celery configuration file
│
├── uploads/                 # Folder for storing uploaded and processed files
│
├── requirements.txt         # All dependencies
│
└── README.md                # Optional: Documentation about how to run the project
