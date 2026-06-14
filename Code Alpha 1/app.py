from flask import Flask, render_template, request
from googletrans import Translator
from gtts import gTTS
import os
import uuid

app = Flask(__name__)

translator = Translator()

AUDIO_FOLDER = "static/audio"
os.makedirs(AUDIO_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def home():
    translated_text = ""
    input_text = ""
    source_lang = "auto"
    target_lang = "hi"
    audio_file = None

    if request.method == "POST":
        input_text = request.form.get("text", "")
        source_lang = request.form.get("source", "auto")
        target_lang = request.form.get("target", "hi")

        if input_text.strip():
            if source_lang == "auto":
                result = translator.translate(input_text, dest=target_lang)
            else:
                result = translator.translate(
                    input_text,
                    src=source_lang,
                    dest=target_lang
                )

            translated_text = result.text

            filename = f"{uuid.uuid4()}.mp3"
            audio_path = os.path.join(AUDIO_FOLDER, filename)

            tts = gTTS(text=translated_text, lang=target_lang)
            tts.save(audio_path)

            audio_file = f"audio/{filename}"

    return render_template(
        "index.html",
        translated_text=translated_text,
        input_text=input_text,
        source_lang=source_lang,
        target_lang=target_lang,
        audio_file=audio_file
    )


if __name__ == "__main__":
    app.run(debug=True)