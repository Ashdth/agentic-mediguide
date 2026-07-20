import cv2


class ImagePreprocessor:

    @staticmethod
    def preprocess(image_path):

        image = cv2.imread(image_path)

        if image is None:
            raise FileNotFoundError(f"Image not found: {image_path}")

        # Resize image (helps OCR)
        image = cv2.resize(
            image,
            None,
            fx=2,
            fy=2,
            interpolation=cv2.INTER_CUBIC
        )

        # Convert to grayscale
        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )

        # Light denoising
        gray = cv2.GaussianBlur(
            gray,
            (3, 3),
            0
        )

        return gray