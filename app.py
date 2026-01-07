import streamlit as st

st.set_page_config(layout="wide")
st.title("AI Video Generator (GitHub Linked)")

col1, col2 = st.columns(2)

with col1:
      st.header("Input")
      prompt = st.text_area("Yahan apna text likhein:", placeholder="A futuristic city at night...")
      generate_btn = st.button("Generate Video")

with col2:
      st.header("Output")
      if generate_btn:
                st.info(f"Generating video for: {prompt}")
                # Yahan AI model video generate karega
                st.video("https://www.w3schools.com/html/mov_bbb.mp4") # Demo video
