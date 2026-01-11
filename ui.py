import gradio as gr
from prompt_enhancer import enhance_prompt
from image_generator import generate_frames
from video_builder import build_video


def generate_video(prompt, style):
    enhanced = enhance_prompt(prompt, style)

    generate_frames(enhanced, num_frames=3)
    build_video("video.mp4", fps=8)

    return "video.mp4"


with gr.Blocks() as demo:
    gr.Markdown("# 🎬 Text to Video Agent")

    prompt_input = gr.Textbox(
        label="Describe your video",
        placeholder="e.g. a running robot in a futuristic city"
    )

    style_input = gr.Dropdown(
        choices=["cinematic", "animation", "realistic"],
        label="Style",
        value="animation"
    )

    generate_button = gr.Button("Generate Video")

    video_output = gr.Video(label="Generated Video")

    generate_button.click(
        fn=generate_video,
        inputs=[prompt_input, style_input],
        outputs=video_output
    )

demo.launch(server_name="0.0.0.0", server_port=7860)


