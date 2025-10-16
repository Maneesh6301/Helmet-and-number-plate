import streamlit as st
from prediction import helmet  # helmet() returns (img_bgr, helmet_count, no_helmet_count)
import cv2
import numpy as np
from PIL import Image
import tempfile
import os

st.title("🧠 YOLOv8 Helmet Detection")
st.write("Upload an image to detect helmets using your trained model.")

# Image upload
uploaded_file = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    # Save uploaded image to a temporary file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as temp_file:
        temp_file.write(uploaded_file.read())
        temp_path = temp_file.name

    # Run YOLOv8 inference using your custom function
    img_bgr, helmet_count, no_helmet_count = helmet(temp_path)

    # Show detection summary
    if helmet_count > 0 and no_helmet_count == 0:
        st.success(f"✅ {helmet_count} person(s) detected wearing helmets.")
    elif no_helmet_count > 0 and helmet_count == 0:
        st.warning(f"⚠️ {no_helmet_count} person(s) detected without helmets.")
    elif helmet_count > 0 and no_helmet_count > 0:
        st.info(f"🪖 {helmet_count} with helmets, 🚫 {no_helmet_count} without helmets.")
    else:
        st.error("❌ No helmet-related detections found.")

    # Convert to RGB for display
    img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
    st.image(img_rgb, caption="Detected Image", use_container_width=True)

    # Clean up temp file
    os.remove(temp_path)