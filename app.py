import streamlit as st
from content_generator import generate_content

st.set_page_config(page_title="AI Marketing Content Generator", page_icon="✨")

st.title("✨ AI Marketing Content Generator")
st.write("Create marketing copy instantly using AI.")

# User Inputs
content_type = st.selectbox("Choose content type:", ["Blog", "Email Campaign", "Social Media Post"])
tone = st.selectbox("Select tone:", ["Professional", "Casual", "Funny", "Inspirational"])
keywords = st.text_input("Enter keywords (comma-separated):")
target_audience = st.text_input("Enter your target audience:")
prompt = st.text_area("Enter your main idea or topic:")

if st.button("Generate Content"):
    with st.spinner("Generating your content..."):
        result = generate_content(content_type, tone, keywords, target_audience, prompt)
        st.subheader("📝 Generated Content")
        st.write(result)
