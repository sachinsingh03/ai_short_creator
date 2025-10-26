# Script to assemble final video
from moviepy import VideoFileClip, AudioFileClip, TextClip, CompositeVideoClip

def assemble_video():

    video = VideoFileClip("data/video/scenes.mp4")
    audio = AudioFileClip("data/audio/voiceover.wav")

    # Set audio using with_audio method
    video = video.with_audio(audio)

    # Read caption text
    with open("data/captions/captions.txt") as f:
        caption_text = f.read()

    # Create text clip with v2.0 syntax - using Windows system font
    subtitle = (
        TextClip(
            text=caption_text, 
            font_size=24, 
            color='white',
            font='C:/Windows/Fonts/arial.ttf'  # Full path to Arial font on Windows
        )
        .with_position(lambda t: ('center', 50+t))
        .with_duration(video.duration)
    )

    final = CompositeVideoClip([video, subtitle])
    final.write_videofile("data/video/final_short.mp4", fps=30)

assemble_video()