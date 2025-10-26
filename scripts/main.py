# Master pipeline script
import generate_script
import generate_images
import animate_images
import generate_voiceover
import create_captions
import assemble_video

# Step by step
generate_script.get_script_and_prompts()
generate_images.generate_images()
animate_images.animate_images()
generate_voiceover.generate_voiceover()
create_captions.create_captions()
assemble_video.assemble_video()
