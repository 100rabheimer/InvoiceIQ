from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from pymongo import MongoClient
from PIL import Image

import pytesseract
import os
import shutil
from pathlib import Path

from invoice_parser import extract_invoice_data


# ==================================================
# TESSERACT OCR CONFIGURATION
# ==================================================

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


# ==================================================
# LOAD ENVIRONMENT VARIABLES
# ==================================================

load_dotenv()


# ==================================================
# CREATE FASTAPI APP
# ==================================================

app = FastAPI(
    title="InvoiceIQ AI Service",
    description="AI-powered invoice OCR and data extraction service",
    version="1.0.0"
)


# ==================================================
# CORS CONFIGURATION
# ==================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# ==================================================
# UPLOAD FOLDER
# ==================================================

UPLOAD_FOLDER = Path("uploads")

UPLOAD_FOLDER.mkdir(exist_ok=True)


# ==================================================
# MONGODB CONNECTION
# ==================================================

MONGO_URI = os.getenv("MONGO_URI")

invoices_collection = None


if MONGO_URI:

    try:

        mongo_client = MongoClient(MONGO_URI)

        database = mongo_client["invoiceiq"]

        invoices_collection = database["invoices"]

        print("MongoDB connected successfully")

    except Exception as error:

        print("MongoDB connection failed:")

        print(error)

else:

    print("MONGO_URI not found in .env file")


# ==================================================
# HOME ROUTE
# ==================================================

@app.get("/")
def home():

    return {
        "message": "InvoiceIQ AI Service is running",
        "status": "success"
    }


# ==================================================
# HEALTH CHECK ROUTE
# ==================================================

@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }


# ==================================================
# OCR FUNCTION
# ==================================================

def extract_text_from_image(image_path: str):

    try:

        print("\nOCR STARTED")

        print("Image path:", image_path)


        # Open image
        image = Image.open(image_path)


        print("Image opened successfully")


        # Extract text using Tesseract OCR
        extracted_text = pytesseract.image_to_string(
            image
        )


        print("OCR COMPLETED")


        print("Extracted text:")

        print(extracted_text)


        return extracted_text.strip()


    except Exception as error:

        print("\nOCR ERROR:")

        print(error)

        return ""


# ==================================================
# PROCESS INVOICE
# ==================================================

@app.post("/process-invoice")
async def process_invoice(
    file: UploadFile = File(...)
):

    try:

        print("\n===================================")

        print("INVOICE PROCESSING STARTED")


        # --------------------------------------------------
        # FILE INFORMATION
        # --------------------------------------------------

        print("Filename:", file.filename)

        print("Content type:", file.content_type)


        # --------------------------------------------------
        # CREATE FILE PATH
        # --------------------------------------------------

        file_path = UPLOAD_FOLDER / file.filename


        # --------------------------------------------------
        # SAVE UPLOADED FILE
        # --------------------------------------------------

        with open(file_path, "wb") as buffer:

            shutil.copyfileobj(
                file.file,
                buffer
            )


        print("File saved successfully")


        # --------------------------------------------------
        # OCR
        # --------------------------------------------------

        extracted_text = extract_text_from_image(
            str(file_path)
        )


        # --------------------------------------------------
        # STRUCTURED DATA EXTRACTION
        # --------------------------------------------------

        structured_invoice = extract_invoice_data(
            extracted_text
        )


        print("STRUCTURED DATA CREATED")

        print(structured_invoice)


        # --------------------------------------------------
        # FINAL INVOICE DATA
        # --------------------------------------------------

        invoice_data = {

            "filename": file.filename,

            "extracted_text": extracted_text,

            "structured_data": structured_invoice

        }


        # --------------------------------------------------
        # SAVE TO MONGODB
        # --------------------------------------------------

        if invoices_collection is not None:

            try:

                invoices_collection.insert_one(
                    invoice_data.copy()
                )

                print("Invoice saved to MongoDB")

            except Exception as error:

                print("MongoDB save error:")

                print(error)


        # --------------------------------------------------
        # DELETE TEMPORARY FILE
        # --------------------------------------------------

        if file_path.exists():

            file_path.unlink()

            print("Temporary file deleted")


        print("INVOICE PROCESSING COMPLETED")

        print("===================================\n")


        # --------------------------------------------------
        # RETURN RESPONSE
        # --------------------------------------------------

        return {

            "message": "Invoice processed successfully",

            "invoice": invoice_data

        }


    except Exception as error:

        print("\nPROCESSING ERROR:")

        print(error)


        return {

            "message": "Invoice processing failed",

            "error": str(error)

        }