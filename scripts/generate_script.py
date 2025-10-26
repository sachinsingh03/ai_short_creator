import subprocess
import re
import os

def get_script_and_prompts(p):
    prompt = (
        f"Create a 30-second YouTube Short script about '{p}'. "
        "Include 3 vivid image prompts for visuals in this format: (Visual: ...)."
    )

    result = subprocess.run(
        ["ollama", "run", "mistral"],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8"   # ✅ fixes UnicodeDecodeError
    )

    script_text = result.stdout

    # ✅ Debug output
    print("----- SCRIPT OUTPUT -----")
    print(script_text)
    print("-------------------------")

    #os.makedirs("data/scripts", exist_ok=True)
    #os.makedirs("data/prompts", exist_ok=True)

    with open("data/scripts/script.txt", "w", encoding="utf-8") as f:
        f.write(script_text)

    # ✅ Flexible regex
    visuals = re.findall(r"Visual[:\-]\s*(.*?)\)", script_text)
    if not visuals:
        # fallback: match lines starting with Visual:
        visuals = re.findall(r"Visual[:\-]\s*(.*)", script_text)

    visuals = [v.strip() for v in visuals if v.strip()]

    with open("data/prompts/prompts.txt", "w", encoding="utf-8") as f:
        for visual in visuals:
            f.write(visual + "\n")

    print(f"Saved script with {len(visuals)} visual prompts!")

prompt = input()
get_script_and_prompts(prompt)
