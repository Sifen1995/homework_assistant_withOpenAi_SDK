import base64
import os


class ImageLoader:
    @staticmethod
    def to_message_content(image_path: str, prompt: str):
        """
        Converts a local image into an OpenAI-compatible message format.
        """
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Image not found at {image_path}")

        # 1. Read and Encode the image
        with open(image_path, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode("utf-8")

        # 2. Determine the mime type (simple check)
        extension = os.path.splitext(image_path)[1].lower().replace(".", "")
        mime_type = f"image/{extension}" if extension in ["png", "jpeg", "jpg", "webp"] else "image/jpeg"

        # 3. Return a Responses API input item (user message with text + image)
        return [
            {
                "role": "user",
                "content": [
                    {"type": "input_text", "text": prompt},
                    {"type": "input_image", "image_url": f"data:{mime_type};base64,{encoded_string}"},
                ],
            }
        ]