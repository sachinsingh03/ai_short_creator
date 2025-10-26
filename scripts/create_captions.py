# Script to create captions using Whisper
import whisper

def create_captions():
    model = whisper.load_model("base")
    result = model.transcribe("data/audio/voiceover.wav")
    print(result["text"])

    with open("data/captions/captions.txt", "w") as f:
        f.write(result["text"])


create_captions()