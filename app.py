
import os
import gradio as gr
import torch

from transformers import pipeline

# Hugging Face model repository
MODEL_ID = "YOUR_HF_USERNAME/bert-ner-conll2003"

# Select GPU if available, otherwise CPU
device = 0 if torch.cuda.is_available() else -1

# Load trained NER model
ner_pipeline = pipeline(
    "token-classification",
    model=MODEL_ID,
    aggregation_strategy="simple",
    device=device
)

# Function to extract entities
def extract_entities(text):

    if not text or not text.strip():
        return []

    results = ner_pipeline(text)

    extracted_entities = []

    for entity in results:

        extracted_entities.append([
            entity["word"],
            entity["entity_group"],
            round(float(entity["score"]), 4),
            entity["start"],
            entity["end"]
        ])

    return extracted_entities


# Create Gradio interface
with gr.Blocks(title="NER Entity Recognition System") as app:

    gr.Markdown(
        """
        # Named Entity Recognition System

        ### BERT-based NER using Hugging Face

        Enter your text below to identify persons,
        organizations, locations and other entities.
        """
    )

    input_text = gr.Textbox(
        label="Enter your text",
        placeholder="Ali works at Microsoft in Karachi.",
        lines=6
    )

    extract_button = gr.Button(
        "Extract Entities",
        variant="primary"
    )

    output_table = gr.Dataframe(
        headers=[
            "Entity",
            "Category",
            "Confidence",
            "Start Position",
            "End Position"
        ],
        datatype=[
            "str", "str", "number", "number", "number"
        ],
        label="Extracted Named Entities"
    )

    extract_button.click(
        fn=extract_entities,
        inputs=input_text,
        outputs=output_table
    )

    gr.Examples(
        examples=[
            ["Ali works at Microsoft in Karachi."],
            ["Apple opened an office in London."],
            ["John visited Pakistan."]
        ],
        inputs=input_text
    )


# Launch application
if __name__ == "__main__":
    app.launch()
