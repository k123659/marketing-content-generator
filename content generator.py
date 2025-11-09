from transformers import pipeline

# Load text-generation model
generator = pipeline("text-generation", model="gpt2")

def generate_content(content_type, tone, keywords, audience, prompt):
    input_text = (
        f"Create a {content_type.lower()} in a {tone.lower()} tone "
        f"targeted to {audience}. Include the following keywords: {keywords}. "
        f"Main topic: {prompt}"
    )

    result = generator(input_text, max_length=200, num_return_sequences=1)
    return result[0]['generated_text']
