import streamlit as st
from coordinator import decide_agent
from memory import add_memory
from sentiment import analyze_sentiment
from ner import extract_entities

st.title("Aniket's AI Agent")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

prompt = st.chat_input("Ask something")

if prompt:
    add_memory(st.session_state.messages, "user", prompt)
    st.chat_message("user").write(prompt)

    with st.spinner("Thinking..."):
        sentiment = analyze_sentiment(prompt)
        entities = extract_entities(prompt)

        response = decide_agent(
            st.session_state.messages,
            prompt
        )

    entity_text = ""

    if entities:
        entity_text += "\n\n**Named Entities Found:**\n"
        for ent in entities:
            entity_text += f"- {ent['text']} → {ent['label']}\n"
    else:
        entity_text = "\n\n**Named Entities Found:** None"

    full_response = f"""
**Sentiment:** {sentiment['label']} {sentiment['emoji']}  
**Score:** {sentiment['compound']:.2f}

{entity_text}

{response}
"""

    add_memory(
        st.session_state.messages,
        "assistant",
        full_response
    )

    st.chat_message("assistant").write(full_response)