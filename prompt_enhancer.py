# prompt_enhancer.py

def enhance_prompt(user_prompt, style):
    return f"""
    A high-quality {style} video scene.
    {user_prompt}.
    Cinematic lighting, detailed environment, smooth camera motion.
    """
