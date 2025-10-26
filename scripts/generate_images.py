from diffusers import StableDiffusionXLPipeline
import torch
import os
def generate_images():
# Load the pipeline
    print("Loading Stable Diffusion XL pipeline...")
    pipe = StableDiffusionXLPipeline.from_pretrained(
        "stabilityai/stable-diffusion-xl-base-1.0",
        torch_dtype=torch.float16,
        use_safetensors=True,
        variant="fp16"
    ).to("cuda")

    # Enable memory efficient attention if available
    try:
        pipe.enable_attention_slicing()
        pipe.enable_model_cpu_offload()
        print("Memory optimizations enabled")
    except:
        print("Some memory optimizations not available")

    # Read prompts
    with open("data/prompts/prompts.txt") as f:
        prompts = [p.strip() for p in f.readlines() if p.strip()]

    print(f"Found {len(prompts)} prompts to process")

    # Generate images
    for i, prompt in enumerate(prompts):
        print(f"Generating image {i+1}/{len(prompts)}: {prompt[:50]}...")
    
        try:
            image = pipe(
                prompt=prompt,
                negative_prompt="blurry, low quality, distorted, deformed",
                num_inference_steps=30,
                guidance_scale=7.0,
                width=1024,
                height=1024
            ).images[0]
        
            # Save image
            image.save(f"data/images/scene_{i+1}.png")
            print(f"Saved: scene_{i+1}.png")
        
        except Exception as e:
            print(f"Error generating image {i+1}: {e}")
            continue

    print("Image generation complete!")

generate_images()