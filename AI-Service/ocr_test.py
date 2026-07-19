from paddleocr import PaddleOCR


print("Creating OCR engine...")


ocr = PaddleOCR(
    lang="en",

    # Unnecessary document processing disable
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False,

    # Windows CPU compatibility fix
    enable_mkldnn=False,

    # CPU threads limit
    cpu_threads=4
)


print("OCR engine ready!")


image_path = r"C:\Users\shaur\Downloads\invoices4.jpg"


print("Starting OCR...")


result = ocr.predict(image_path)


print("OCR completed!")


for res in result:

    print("\n================ OCR RESULT ================\n")

    print(res)