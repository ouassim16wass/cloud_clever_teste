import base64
import os
from mistralai import Mistral
from .config import settings


def ocr_mistral_image_bytes(image_bytes: bytes) -> str:
    client = Mistral(api_key=settings.mistral_api_key)

    image_data = base64.b64encode(image_bytes).decode("utf-8")

    response = client.chat.complete(
        model="pixtral-12b-2409",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": "Extract all readable text from this image. Only return the extracted text."
                    },
                    {
                        "type": "image_url",
                        "image_url": f"data:image/png;base64,{image_data}",
                    },
                ],
            }
        ],
    )

    return response.choices[0].message.content


def ocr_mistral_image_path(image_path: str) -> str:
    with open(image_path, "rb") as f:
        data = f.read()
    return ocr_mistral_image_bytes(data)
