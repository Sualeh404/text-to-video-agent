import subprocess

def build_video(output_name="output.mp4", fps=8):
    command = [
        "ffmpeg",
        "-y",
        "-framerate", str(fps),
        "-i", "frames/frame_%03d.png",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        output_name
    ]

    subprocess.run(command)
