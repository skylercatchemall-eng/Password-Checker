
import streamlit as st
import string

COMMON_PASSWORDS = [
    "password",
    "password123",
    "123456",
    "123456789",
    "qwerty",
    "admin",
    "letmein",
    "welcome"
]


def check_password(password):
    score = 0
    feedback = []


    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters. 12 or more is better.")

    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")


    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")


    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("Consider including numbers.")


    if any(c in string.punctuation for c in password):
        score += 1
    else:
        feedback.append("Consider including special characters.")


    if password.lower() in COMMON_PASSWORDS:
        score = 0
        feedback.append("This is a commonly used password.")


    if len(password) >= 3 and len(set(password)) == 1:
        score = 0
        feedback.append("Avoid repeating the same character.")


    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    else:
        strength = "Strong"

    return strength, score, feedback



st.set_page_config(
    page_title="Password Strength Checker",
    page_icon="🔐"
)

st.title("🔐 Password Strength Checker")
st.write("Evaluate password strength and receive security recommendations.")

st.info(
    "Educational demonstration: Only enter fictional sample "
    "passwords. Do not enter your real passwords."
)

password = st.text_input(
    "Enter a sample password, don't use a real one",
    type="password"
)

if st.button("Check Password"):
    if not password:
        st.warning("Please enter a sample password.")
    else:
        strength, score, feedback = check_password(password)

        st.subheader("Results")

        st.metric("Password Strength", strength)
        st.progress(score / 6)

        st.write(f"Security score: {score}/6")

        if feedback:
            st.subheader("Suggestions")
            for suggestion in feedback:
                st.write("•", suggestion)
        else:
            st.success("No basic improvements suggested!")

        st.caption(
            "This is a basic educational estimate, "
            "not a guarantee of password security."
        )
