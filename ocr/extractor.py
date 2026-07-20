import cv2
import easyocr

from ocr.preprocess import ImagePreprocessor


class PrescriptionOCR:

    def __init__(self):

        print("Loading EasyOCR...")

        self.reader = easyocr.Reader(
            ['en'],
            gpu=False
        )

        print("EasyOCR Loaded Successfully!")

    def extract_text(self, image_path: str):

        # ----------------------------------
        # Step 1: Preprocess Image
        # ----------------------------------

        processed_image = ImagePreprocessor.preprocess(image_path)

        # Save processed image (for debugging)
        temp_path = "ocr/processed_prescription.jpg"
        cv2.imwrite(temp_path, processed_image)

        # ----------------------------------
        # Step 2: OCR
        # ----------------------------------

        results = self.reader.readtext(
            processed_image,
            detail=1
        )

        extracted_text = []

        total_confidence = 0.0
        valid_detections = 0

        print("\nDetected Text:\n")

        for detection in results:

            # EasyOCR returns:
            # [bounding_box, text, confidence]

            bbox, text, confidence = detection

            # Ignore garbage detections
            if confidence < 0.40:
                continue

            print(f"{text} ({confidence:.2f})")

            extracted_text.append(text)

            total_confidence += confidence
            valid_detections += 1

        # ----------------------------------
        # Step 3: Average Confidence
        # ----------------------------------

        if valid_detections > 0:
            average_confidence = total_confidence / valid_detections
        else:
            average_confidence = 0.0

        print("\n--------------------------------------")
        print(f"Average OCR Confidence : {average_confidence:.2f}")
        print("--------------------------------------\n")

        # ----------------------------------
        # Step 4: Return OCR Result
        # ----------------------------------

        return {
            "text": "\n".join(extracted_text),
            "confidence": average_confidence
        }