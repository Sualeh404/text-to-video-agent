from prompt_enhancer import enhance_prompt
from image_generator import generate_frames
from video_builder import build_video

print("🎬 Text to Video Agent")

prompt = input("Describe your video: ")
style = input("Choose a style (cinematic, animation, realistic): ")

enhanced = enhance_prompt(prompt, style)

print("\n🎥 Generating frames...")
generate_frames(enhanced, num_frames=6)

print("\n🎞️ Building video...")
build_video("video.mp4", fps=8)

print("\n✅ Video saved as video.mp4")
