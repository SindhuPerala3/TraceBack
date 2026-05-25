import streamlit as st
from database import insert_missing_person

st.set_page_config(page_title="File A Report")

st.title("File A Report")

name = st.text_input("Full Name")
age = st.number_input("Age", min_value=0)
gender = st.selectbox("Gender", ["Male", "Female", "Other"])
aadhar = st.text_input("Aadhar Number")
last_seen = st.text_input("Last Seen Location")
date_missing = st.date_input("Date Missing")

# NEW FIELDS
height = st.number_input("Height (cm)", min_value=0)
weight = st.number_input("Weight (kg)", min_value=0)
body_type = st.selectbox("Body Type", ["Slim", "Average", "Athletic", "Heavy"])
tattoos = st.text_input("Tattoos")
moles = st.text_input("Moles")
skin_color = st.selectbox("Skin Color", ["Fair", "Medium", "Dark"])
hair_color = st.selectbox("Hair Color", ["Black", "Brown", "Blonde", "Gray"])

contact = st.text_input("Contact")
photo = st.file_uploader("Upload Photo", type=["jpg", "jpeg", "png"])


if st.button("Submit Report"):

    if photo:

        success = insert_missing_person(
            name,
            age,
            gender,
            aadhar,
            last_seen,
            date_missing,
            height,
            weight,
            body_type,
            tattoos,
            moles,
            skin_color,
            hair_color,
            contact,
            photo
        )

        if success:
            st.success("Report saved")

        else:
            st.error("Face not detected")