import streamlit as st
import google.generativeai as genai

# 1. Setup the Page
st.set_page_config(page_title="Gemini Chatbot", layout="centered")
st.title("🤖 Simple Gemini Chatbot")

# 2. Securely handle the API Key
# For simplicity, we use a sidebar input. In production, use secrets.
api_key = "AIzaSyC5DnSjJrhZUE8mjgnMK3j8WPEDVFICL_A"

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-2.5-flash") # Fastest/cheapest model

    # 3. Initialize Chat History
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # 4. Display Chat History
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # 5. Chat Input
    if prompt := st.chat_input("Ask me anything..."):
        # Add user message to state and display
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # 6. Generate AI Response
        with st.chat_message("assistant"):
            try:
                # We send the whole history to maintain context
                # Convert our history format to Gemini's format
                response = model.generate_content(prompt)
                full_response = response.text
                st.markdown(full_response)
                
                # Add assistant message to history
                st.session_state.messages.append({"role": "assistant", "content": full_response})
            except Exception as e:
                st.error(f"Error: {e}")

else:
    st.info("Please enter your Gemini API Key in the sidebar to start.")