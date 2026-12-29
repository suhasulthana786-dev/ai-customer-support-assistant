
import streamlit as st
from google import genai
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
st.set_page_config(
    page_title="AI Customer Support Assistant",
    page_icon="🤖",
    layout="centered"
)
# Professional chatbot styling
st.markdown("""
<style>
.stApp {
    background-color: #F5F7FB;
}

.main .block-container {
    max-width: 1000px;
    padding-top: 3rem;
}

h1 {
    color: #172554;
    font-weight: 800;
}

.stChatMessage {
    background-color: white;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 15px;
    margin-bottom: 12px;
}

.stChatInput {
    border-radius: 14px;
}

[data-testid="stSidebar"] {
    background-color: #E8EEF9;
}
</style>
""", unsafe_allow_html=True)
st.title("🤖 NovaAssist AI")
st.caption("Your intelligent customer experience, powered by Gemini.")

# Sample customer knowledge base

# Sample customer knowledge base for the NovaAssist demo
knowledge_base = {
    "delivery": """
    Standard delivery takes 3–5 business days.
    Delivery timelines may vary depending on the customer's location.
    If an order is delayed, customers should contact customer support
    with their order details.
    """,

    "refund": """
    Refunds are processed within 5–7 business days after approval.
    The time taken for the amount to appear may depend on the
    customer's bank or payment provider.
    Customers can contact support for refund updates.
    """,

    "payment": """
    We accept credit cards, debit cards and online payments.
    Customers should check with their bank if a payment fails.
    Never share card PINs, passwords or OTPs with anyone.
    """,

    "support": """
    Our customer support team is available Monday to Friday.
    Customers can contact support for help with orders,
    delivery, payments and refunds.
    """,

    "services": """
    We provide online order assistance, delivery updates,
    payment support and refund assistance.
    """,

    "contact": """
    Customers can contact our customer support team for
    assistance with their orders and services.
    """,

    "hours": """
    Customer support is available Monday to Friday.
    Exact opening and closing times are not specified.
    """
}



                                               


# Create answers using Gemini and conversation history
def get_answer(question, chat_history):
    try:
        history_text = ""

        for message in chat_history:
            role = message["role"].capitalize()
            content = message["content"]
            history_text += f"{role}: {content}\n"

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=f"""
You are NovaAssist AI, a professional and friendly
customer support assistant.

Use the following knowledge base:
{knowledge_base}

Previous conversation:
{history_text}

Instructions:
- Understand the full conversation before answering.
- Use previous messages to understand follow-up questions.
- Give clear, polite and helpful answers.
- Do not invent company policies, prices or details.
- If the information is unavailable, politely say so.

Customer's latest question:
{question}
"""
        )

        return response.text

    except Exception as e:
        return f"Sorry, something went wrong: {e}"


# Store conversation history
# Store conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Welcome message
if not st.session_state.messages:
    with st.chat_message("assistant"):
        st.write(
            "👋 Hello! Welcome to NovaAssist AI!"
            "\n\nI'm your intelligent customer support assistant. "
            "I'm here to help you with delivery, payments, "
            "refunds and customer support."
            "\n\nHow can I help you today?"
        )

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])
# Clear chat button
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()
# Accept customer questions
question = st.chat_input("Ask me anything about our services...")
st.markdown("### 💡 Quick Questions")

col1, col2 = st.columns(2)

with col1:
    if st.button("🚚 Delivery Time"):
        question = "What is the delivery time?"

    if st.button("💳 Payment Methods"):
        question = "What payment methods do you accept?"

with col2:
    if st.button("💰 Refund Policy"):
        question = "What is your refund policy?"

    if st.button("🕒 Support Hours"):
        question = "What are your support hours?"

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("🤖 NovaAssist is thinking..."):
            answer = get_answer(
                question,
                st.session_state.messages[:-1]
            )

        st.write(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })


# Professional Sidebar

st.sidebar.title("🤖 NovaAssist AI")

st.sidebar.caption("Your Intelligent Support Companion")

st.sidebar.divider()

st.sidebar.subheader("About Us")
st.sidebar.write(
    "NovaAssist AI provides smart and reliable "
    "customer support powered by Gemini."
)

st.sidebar.subheader("Our Services")

st.sidebar.markdown("""
- 📦 Order Assistance
- 🚚 Delivery Updates
- 💳 Payment Support
- 💰 Refund Assistance
""")

st.sidebar.divider()

st.sidebar.subheader("🕒 Support Availability")
st.sidebar.write("Monday – Friday")

st.sidebar.divider()

st.sidebar.caption("Powered by Google Gemini")
st.sidebar.caption("© 2026 NovaAssist AI")
