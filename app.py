"""
Image Analysis App using DigitalOcean Gradient (Qwen model).

Set MODEL_ACCESS_KEY in your environment before running:
    export MODEL_ACCESS_KEY=your_key_here
    python app.py
"""

import base64
import os
from io import BytesIO

import gradio as gr
from dotenv import load_dotenv
from gradient import Gradient
from PIL import Image

load_dotenv()

QWEN_MODEL_ID = "alibaba-qwen3-32b"

_client: Gradient | None = None


def get_client() -> Gradient:
    """Return a cached Gradient client, initializing it on first call."""
    global _client
    if _client is None:
        key = os.environ.get("MODEL_ACCESS_KEY")
        if not key:
            raise ValueError(
                "MODEL_ACCESS_KEY environment variable is not set. "
                "Please set it before running the app."
            )
        _client = Gradient(model_access_key=key)
    return _client


def image_to_base64(image: Image.Image) -> str:
    """Convert a PIL Image to a base64-encoded JPEG string."""
    buffer = BytesIO()
    image.convert("RGB").save(buffer, format="JPEG")
    return base64.b64encode(buffer.getvalue()).decode("utf-8")


def analyze_image(image: Image.Image, question: str) -> str:
    """Send the image to the Qwen model and return its description."""
    if image is None:
        return "Please upload an image first."

    question = question.strip() or "What is in this image? Describe it in detail."

    try:
        client = get_client()
        b64 = image_to_base64(image)
        response = client.chat.completions.create(
            model=QWEN_MODEL_ID,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{b64}"
                            },
                        },
                        {"type": "text", "text": question},
                    ],
                }
            ],
            max_tokens=512,
        )
        return response.choices[0].message.content
    except ValueError as exc:
        return f"Configuration error: {exc}"
    except Exception as exc:  # noqa: BLE001
        return f"Error calling the model: {exc}"


with gr.Blocks(title="Qwen Image Analyzer") as demo:
    gr.Markdown("# 🖼️ Qwen Image Analyzer\nUpload an image and ask Qwen what's in it.")

    with gr.Row():
        with gr.Column():
            img_input = gr.Image(type="pil", label="Upload Image")
            question_input = gr.Textbox(
                label="Question (optional)",
                placeholder="What is in this image? Describe it in detail.",
            )
            submit_btn = gr.Button("Analyze", variant="primary")
        with gr.Column():
            output = gr.Textbox(label="Qwen's Response", lines=12)

    submit_btn.click(
        fn=analyze_image,
        inputs=[img_input, question_input],
        outputs=output,
    )

if __name__ == "__main__":
    demo.launch()
