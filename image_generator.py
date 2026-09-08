from io import BytesIO

from openai import OpenAI
from config import OPENAI_API_KEY, require_key


def generate_image(prompt):
    """Create an image from a natural-language prompt."""
    client = OpenAI(api_key=require_key("OPENAI_API_KEY", OPENAI_API_KEY))

    response = client.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        size="1024x1024"
    )

    return _image_result(response)


def edit_image(image_bytes: bytes, prompt: str, filename: str = "source.png"):
    """Edit an uploaded image according to a natural-language prompt."""
    if not image_bytes:
        raise ValueError("Upload an image before requesting an edit.")

    client = OpenAI(api_key=require_key("OPENAI_API_KEY", OPENAI_API_KEY))
    image_file = BytesIO(image_bytes)
    image_file.name = filename
    response = client.images.edit(
        model="gpt-image-1",
        image=image_file,
        prompt=prompt,
        size="1024x1024",
    )
    return _image_result(response)


def _image_result(response):
    if not response.data:
        raise RuntimeError("The image service returned no image data.")
    image = response.data[0]
    if image.url:
        return image.url
    if image.b64_json:
        return f"data:image/png;base64,{image.b64_json}"
    raise RuntimeError("The image service returned no image data.")
