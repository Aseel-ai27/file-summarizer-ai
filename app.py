import os
import gradio as gr
from google import genai
from google.genai import types

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

def summarize_file(file):
    with open(file.name, "r", encoding="utf-8") as f:
        text = f.read()
    prompt = f"لخص النص التالي في نقاط بسيطة:\n {text}"
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction="انت قارىء ملفات و نصوص طويلة"
        )
    )
    return response.text

app = gr.Interface(
    fn=summarize_file,
    inputs=gr.File(label="ارفع الملف النصي هنا"),
    outputs=gr.Textbox(label="ملخص الملف"),
    title="قارئ الملفات الذكي",
    theme=gr.themes.Soft(primary_hue="blue")
)

app.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))
