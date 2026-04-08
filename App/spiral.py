import streamlit as st
import cv2
from skimage import feature
import joblib
import numpy as np
import os

model_path = '../Models/spiral_rf.joblib'
spiral_model = joblib.load(model_path)

def quantify_image(image):
    features = feature.hog(image, orientations=9,
                           pixels_per_cell=(10, 10), cells_per_block=(2, 2),
                           transform_sqrt=True, block_norm="L1")
    return features

def test_single_image_prediction(model, image_path):
    # Read the image from the specified file path
    image = cv2.imread(image_path)
    # Check if the image is successfully read
    if image is None:
        st.error(f"Failed to read the image from the specified path: {image_path}")
        return
    
    output = image.copy()
    output = cv2.resize(output, (128, 128))
    # Pre-process the image
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    resized_image = cv2.resize(gray_image, (200, 200))
    thresholded_image = cv2.threshold(resized_image, 0, 255,
                                      cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU)[1]
    # Quantify the image and make predictions based on the extracted features
    features = quantify_image(thresholded_image)
    preds = model.predict([features])
    label = "PARKINSONS" if preds[0] else "HEALTHY"

    # Draw the colored class label on the output image
    color = (0, 255, 0) if label == "HEALTHY" else (255, 0, 0)
    cv2.putText(output, label, (3, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
    
    # Display the output image
    st.image(output, caption='Predicted Image', use_column_width=True)
    return label

def app():
    with open("style.css") as source_des:
        st.markdown(f"<style>{source_des.read()}</style>", unsafe_allow_html=True)
    
    st.markdown("<h1 style='text-align: center;'>Parkinson's Spiral Drawing</h1>", unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("Upload Image", type=["png", "jpg", "jpeg"])

# Apply the custom CSS to the specific markdown
    st.markdown(f"<div class='centered-text'>( Or )</div>", unsafe_allow_html=True)
    file_path_manual = st.text_input("Enter Image File Path")
    
    if file_path_manual and os.path.exists(file_path_manual):
        file_path = file_path_manual
    elif uploaded_file:
        file_path = "temp_image." + uploaded_file.name.split(".")[-1]
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
    else:
        file_path = None

    if st.button('Predict') and file_path:
        label = test_single_image_prediction(spiral_model, file_path)
        st.write(label)

if __name__=='__main__':
    app()
