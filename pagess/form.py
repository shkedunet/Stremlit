import streamlit as st


st.title("Pet Adoption Form")
st.write("Please fill out the form below to adopt a pet.")
name = st.text_input("Your Name")
email = st.text_input("Your Email")
phone = st.text_input("Your Phone Number")
pet_type = st.selectbox("Type of Pet", ["Dog", "Cat", "Other"])
vaccine_done = st.checkbox("Have you vaccinated your pet?")
dob = st.date_input("Date of Birth of Pet")
time_selected = st.time_input("Preferred Time for Adoption")
age = st.slider("Age of Pet (in years)", min_value=0, max_value=30, value=1)
gender = st.selectbox("Gender of Pet",["Male","Female"])
vaccines = st.multiselect("Vaccines Required", ["Rabies", "Distemper", "Parvovirus", "Feline Leukemia", "Other"])
submit_button = st.button("Submit")

if submit_button:
    if not name or not email or not phone:
        st.error("Please fill out all required fields.")
    else:
        # Here you would typically handle the form submission, e.g., save to a database or send an email
        st.success("Form submitted successfully!")
        st.write("Thank you for your interest in adopting a pet!")
        st.success("Thank you for your submission!")
        st.write(f"Name: {name}")
        st.write(f"Email: {email}")
        st.write(f"Phone: {phone}")
        st.write(f"Type of Pet: {pet_type}")
        st.write(f"Vaccinated: {'Yes' if vaccine_done else 'No'}")
        st.write(f"Date of Birth: {dob}")
    