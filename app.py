import streamlit as st
import random
import string
from datetime import datetime

st.set_page_config(page_title="🔐 Password Generator", page_icon="🔐", layout="centered")

st.title("🔐 Password Generator for Customers")
st.markdown("Generate secure passwords instantly and download them for your clients.")

# User inputs
col1, col2 = st.columns(2)
with col1:
    num_passwords = st.number_input("How many passwords?", min_value=1, value=5, step=1)
with col2:
    length = st.number_input("Length (characters)?", min_value=8, max_value=64, value=16, step=1)

use_numbers = st.checkbox("Include numbers (0-9)", value=True)
use_symbols = st.checkbox("Include symbols (!@#$ etc.)", value=True)

label = st.text_input("Optional label (e.g. Client: Amofah Eben Corperation)", placeholder="Client name or project")

# Generate button
if st.button("Generate Passwords", type="primary"):
    # Build character pool
    characters = string.ascii_letters
    if use_numbers:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    # Generate multiple passwords (this fixes the "only one" problem forever)
    passwords = [
        ''.join(random.choice(characters) for _ in range(length))
        for _ in range(num_passwords)
    ]

    # Show results
    st.success(f"🎉 Generated {num_passwords} passwords!")
    for i, pwd in enumerate(passwords, 1):
        st.code(pwd, language=None)

    # Create downloadable file
    timestamp = datetime.now().strftime("%Y-%m-%d %H-%M")
    content = f"--- {timestamp} | {label or 'Untitled Batch'} ---\n"
    for i, pwd in enumerate(passwords, 1):
        content += f"Password {i}: {pwd}\n"
    content += "---\n"

    download_name = f"passwords_{timestamp}.txt"

    st.download_button(
        label="📥 Download as .txt file",
        data=content,
        file_name=download_name,
        mime="text/plain"
    )

    st.info("Send this file directly to your customer!")

st.caption("\nBuilt with Streamlit • Ready to deploy for free")