# Script to generate voiceover using TTS
from TTS.api import TTS
import os

def narration_script():
    # Create output directory if it doesn't exist
    
    with open("data/scripts/script.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()
    
    narration_lines = []
    for line in lines:
        if line.strip().startswith("Narrator"):
            # Remove the 'Narrator (Voiceover): ' prefix
            narration = line.split(":", 1)[1].strip()
            narration_lines.append(narration)
    
    with open("data/narration/narration.txt", "w", encoding="utf-8") as f:
        f.write("\n\n".join(narration_lines))
    
    print("✅ Only narration lines saved to data/narration/narration.txt!")

def generate_voiceover():
    narration_script()
    
    # Create output directory if it doesn't exist
    
    print("Loading TTS model...")
    tts = TTS(model_name="tts_models/en/ljspeech/vits")
    tts.to("cuda")
    
    # Read the narration file with proper encoding
    with open("data/narration/narration.txt", "r", encoding="utf-8") as f:
        text = f.read()
    
    print("Generating voiceover...")
    tts.tts_to_file(text=text, file_path="data/audio/voiceover.wav")
    print("✅ Voiceover generated successfully!")

narration_script()
generate_voiceover()