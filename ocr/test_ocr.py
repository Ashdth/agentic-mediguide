from ocr.extractor import PrescriptionOCR
from ocr.parser import parse_prescription

ocr = PrescriptionOCR()

ocr_result = ocr.extract_text(
    "ocr/sample_images/prescription1.png"
)

print("\nOCR OUTPUT\n")
print(ocr_result)

print("\nAI OUTPUT\n")

result = parse_prescription(
    ocr_result["text"]
)

print(result)