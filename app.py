import streamlit as st
import ollama
from PIL import Image
import io

# Page Config
st.set_page_config(
    page_title="Handwriting to Text Converter",
    page_icon="📝",
    layout="wide"
)

# Sidebar - Configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # Model Selection
    model_name = st.text_input(
        "Ollama Model Name",
        value="qwen3-vl:2b",  # Default as requested, easy to change if user meant qwen2.5-vl etc.
        help="Make sure you have pulled this model using 'ollama pull <model_name>'"
    )
    
    SERVER_URL = st.text_input(
        "Ollama Server URL",
        value="http://localhost:11434",
        help="Default is http://localhost:11434"
    )

    st.divider()
    st.markdown("""
    ### How to use:
    1. Make sure **Ollama** is running.
    2. Enter the correct model name (e.g., `qwen2.5-vl`, `llava`, etc.).
    3. Upload an image of handwritten text.
    4. Click **Convert**.
    """)

# Main Interface
st.title("📝 Handwriting to Text Converter")
st.markdown("Upload a handwritten note image, and this app will transcribe it using your local Ollama model.")

# File Uploader
uploaded_file = st.file_uploader("Choose an image...", type=['png', 'jpg', 'jpeg'])
camera_input = st.camera_input("Or take a picture")

image_to_process = None

if uploaded_file is not None:
    image_to_process = uploaded_file
elif camera_input is not None:
    image_to_process = camera_input

if image_to_process:
    # Display the image
    image = Image.open(image_to_process)
    st.image(image, caption='Uploaded Image', use_container_width=True)
    
    # Convert Button
    if st.button("🔍 Convert to Text", type="primary"):
        with st.spinner(f"Processing with {model_name}..."):
            try:
                # Convert image to bytes for Ollama
                img_byte_arr = io.BytesIO()
                image.save(img_byte_arr, format=image.format if image.format else 'PNG')
                img_bytes = img_byte_arr.getvalue()

                # Prompt for the model
                prompt = "이 이미지의 손글씨를 텍스트로 변환해줘. 다른 설명 없이 오직 텍스트 내용만 출력해. (Transcribe the handwritten text in this image. Output only the text content without any other description.)"

                # Setup Ollama client manually if needed, but the library usually handles localhost automatically.
                # If custom URL is needed, we might need to configure Client.
                # For simplicity, we use the default client, but respect the URL if we were using requests.
                # The 'ollama' python library connects to localhost:11434 by default.
                # If the user changes it, we need to set OLLAMA_HOST env var or use Client.
                
                client = ollama.Client(host=SERVER_URL)
                
                response = client.chat(
                    model=model_name,
                    messages=[
                        {
                            'role': 'user',
                            'content': prompt,
                            'images': [img_bytes]
                        }
                    ]
                )
                
                transcribed_text = response['message']['content']
                
                # Success
                st.success("Conversion Complete!")
                st.text_area("Transcribed Text", value=transcribed_text, height=300)
                
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
                st.info("Make sure Ollama is running (`ollama serve`) and the model is pulled.")

else:
    st.info("Please upload an image or take a photo to start.")
