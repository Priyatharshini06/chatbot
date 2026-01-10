import streamlit as st
import google.generativeai as genai

# 1. Setup the Page
st.set_page_config(page_title="Gemini Chatbot", layout="centered")
st.title("🤖 Simple Gemini Chatbot")

# 2. Sidebar for User API Key and Instructions
with st.sidebar:
    st.header("Settings")
    api_key = st.text_input("Enter your Gemini API Key:", type="password")
    
    st.divider() # Adds a visual line separator
    
    # Instructions for users who don't have a key
    st.subheader("How to get an API Key?")
    st.markdown("""
    1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey).
    2. Sign in with your Google account.
    3. Click on the **'Create API key'** button.
    4. Copy the key and paste it in the input box above.
    """)
    st.info("Gemini 1.5 Flash is usually free to use within certain limits.")

# Check if API Key is provided
if api_key:
    try:
        genai.configure(api_key=api_key)
        # Using gemini-1.5-flash for stability
        model = genai.GenerativeModel("gemini-2.5-flash")

        # 3. Initialize Chat History
        if "messages" not in st.session_state:
            st.session_state.messages = []

        # 4. Display Chat History
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # 5. Chat Input
        if prompt := st.chat_input("Ask me anything..."):
            # Add user message to history and display
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            # 6. Generate AI Response
            with st.chat_message("assistant"):
                try:
                    response = model.generate_content(prompt)
                    full_response = response.text
                    st.markdown(full_response)
                    
                    # Add assistant message to history
                    st.session_state.messages.append({"role": "assistant", "content": full_response})
                except Exception as e:
                    st.error(f"An error occurred: {e}")
                    
    except Exception as e:
        st.error("Invalid API Key. Please check the key and try again.")

else:
    # Initial message
    st.warning("Please enter your Gemini API Key in the sidebar to start the chat.")
