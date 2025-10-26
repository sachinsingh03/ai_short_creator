# animate_images.py

# animate_images.py
import os
from moviepy import ImageClip, concatenate_videoclips
from moviepy.video.fx import Resize

def count_images(folder_path):
    img_extension = ('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.webp')
    count = 0
    for file_name in os.listdir(folder_path):
        if file_name.endswith(img_extension):
            count +=1
    return count

def animate_images():
    count = count_images('data/images')
    clips = []
    for i in range(1, count):
        # Create image clip with duration set in constructor
        clip = ImageClip(f"data/images/scene_{i}.png", duration=5)
        
        # Apply resize effect using the new class-based syntax
        clip = clip.with_effects([Resize(width=1080)])
        
        # Apply Ken Burns zoom effect manually using resized method
        clip = clip.resized(lambda t: 1 + 0.1 * t / 5)
        
        clips.append(clip)

    final_clip = concatenate_videoclips(clips, method="compose")
    final_clip.write_videofile("data/video/scenes.mp4", fps=30)

animate_images()