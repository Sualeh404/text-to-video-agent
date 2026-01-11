from diffusers import StableDiffusionPipeline
import torch
import os

pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float32
).to("cpu")

def generate_frames(prompt, num_frames=3):
    os.makedirs("frames", exist_ok=True)

    for i in range(num_frames):
        frame_prompt = (
            prompt
            + f", animation style, running motion, frame {i+1}"
        )

        image = pipe(
            frame_prompt,
            num_inference_steps=15
        ).images[0]

        filename = f"frames/frame_{i:03d}.png"
        image.save(filename)

        print(f"Saved {filename}")
