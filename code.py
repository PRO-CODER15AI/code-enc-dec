import streamlit as st

# Helper function to shift characters
def shift_char(c, amount):
    if not c.isalpha():
        return c
    base = ord('a') if c.islower() else ord('A')
    code = ord(c) - base
    code = (code + amount) % 26
    return chr(base + code)

# Encode: even index +2, odd index -2
def encode(text):
    return ''.join(
        shift_char(c, 2 if i % 2 == 0 else -2)
        for i, c in enumerate(text)
    )

# Decode: reverse the process
def decode(text):
    return ''.join(
        shift_char(c, -2 if i % 2 == 0 else 2)
        for i, c in enumerate(text)
    )

# Streamlit UI
st.title("🔐 Alternate Letter Encoder/Decoder")

option = st.radio("Choose an option:", ["Encode", "Decode"])
sentence = st.text_input("Enter your sentence:")

if st.button("Process"):
    if option == "Encode":
        result = encode(sentence)
    else:
        result = decode(sentence)
    st.success(f"Result: {result}")