import gradio as gr
import os
from utils import generate_study_guide

def create_guide(lecture_text):
    """
    Generate a study guide from lecture text using OpenAI.
    """
    if not lecture_text or lecture_text.strip() == "":
        return "Please paste your lecture notes or transcript."
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "⚠️ Set OPENAI_API_KEY in this Space's secrets to enable inference."
    
    try:
        guide = generate_study_guide(lecture_text, api_key)
        return guide
    except Exception as e:
        return f"❌ Error generating study guide: {str(e)}"

# Example lecture snippets
examples = [
    ["The cell membrane is a phospholipid bilayer that surrounds the cell, providing structure and regulating what enters and exits. It is semi-permeable, meaning only certain molecules can pass through. Key components include phospholipids, cholesterol, proteins, and carbohydrates. Transport mechanisms include passive diffusion, facilitated diffusion, and active transport."],
    ["World War II began in 1939 when Germany invaded Poland. Major powers included the Allies (UK, US, USSR) and the Axis (Germany, Italy, Japan). Key events: D-Day (1944), Battle of Stalingrad, atomic bombs on Hiroshima and Nagasaki. The war ended in 1945 with Axis defeat. It led to the Cold War and the formation of the United Nations."],
    ["Python is a high-level, interpreted programming language known for readability. It supports multiple paradigms: procedural, object-oriented, and functional. Key features: dynamic typing, garbage collection, extensive standard library. Common uses: web development, data science, automation, AI. Frameworks: Django, Flask, TensorFlow."]
]

with gr.Blocks(title="StudyGuide AI", theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """
        # 📚 StudyGuide AI
        **Turn your lecture notes into a structured study guide in seconds.**  
        Paste your lecture transcript or notes below, and get key concepts, practice questions, and a condensed timeline.
        """
    )
    
    with gr.Row():
        with gr.Column(scale=2):
            lecture_input = gr.Textbox(
                label="Lecture Notes / Transcript",
                placeholder="Paste your lecture content here...",
                lines=10,
            )
            generate_btn = gr.Button("Generate Study Guide", variant="primary", size="lg")
        with gr.Column(scale=3):
            output = gr.Markdown(label="Your Study Guide", value="Your study guide will appear here.")
    
    gr.Examples(
        examples=examples,
        inputs=lecture_input,
        label="Try these example lectures",
    )
    
    generate_btn.click(
        fn=create_guide,
        inputs=lecture_input,
        outputs=output,
    )

if __name__ == "__main__":
    demo.launch()
# idk
# tweak
# recheck this
# nudge
# trying
