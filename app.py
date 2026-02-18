import streamlit as st
import pandas as pd
import numpy as np
import time

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="🚀 Futuristic AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
body {
    background-color: #0f172a;
}
.main {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: white;
}
.stTextInput>div>div>input {
    background-color: #1e293b;
    color: white;
}
.stButton>button {
    background: linear-gradient(90deg, #00f5ff, #8a2be2);
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SAMPLE POKEMON DATA ----------------
pokemon_df = pd.DataFrame({
    "Name": ["Pikachu", "Charmander", "Bulbasaur", "Squirtle", "Eevee"],
    "Type": ["Electric", "Fire", "Grass", "Water", "Normal"]
})

# ---------------- TITLE ----------------
st.title("🤖 Futuristic AI Chatbot Dashboard")
st.write("Welcome to the next-generation AI assistant interface ⚡")

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙ Control Panel")

chart_type = st.sidebar.radio("Select Chart Type", ["Line Chart", "Bar Chart"])
data_size = st.sidebar.slider("Data Points", 50, 500, 100)

st.sidebar.write("Built with ❤️ using Streamlit")

# ---------------- TEXT FORMATTING SECTION ----------------
st.divider()
st.subheader("📝 Text & Markdown Formatting Demo")

st.header("This is a header")
st.subheader("This is a subheader")

st.markdown("""
This is **bold** text  
This is *italic* text  
This is `inline code`  

Visit [Streamlit Website](http://streamlit.io)
""")

st.code("for i in range(5):\n    print(i)", language='python')

# ---------------- USER INPUT FORM SECTION ----------------
st.divider()
st.subheader("📝 User Information Form")

name = st.text_input("Enter your name:")
about = st.text_area("Tell us about yourself:")
age = st.number_input("Enter your age:", min_value=0, max_value=120, value=25)
fav_number = st.slider("Choose your favorite number:", 0, 100, 50)

pokemon = st.selectbox("Choose your favorite Pokemon:", options=pokemon_df["Name"])
types = st.multiselect("Select your favorite types:", options=pokemon_df["Type"].unique())

agree = st.checkbox("I agree to the terms and conditions")

if st.button("Submit"):
    if agree:
        st.success(f"""
        ✅ Submission Successful!
        
        Name: {name}  
        Age: {age}  
        Favorite Number: {fav_number}  
        Favorite Pokemon: {pokemon}  
        Selected Types: {', '.join(types)}
        """)
    else:
        st.warning("⚠ Please agree to the terms and conditions.")

# ---------------- CHAT SECTION ----------------
st.divider()
st.subheader("💬 Chat with AI")

if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.text_input("Type your message here...")

if st.button("Send 🚀"):
    if user_input:
        st.session_state.messages.append(("You", user_input))
        ai_response = f"AI 🤖: You said '{user_input}'. This is a futuristic AI response!"
        time.sleep(1)
        st.session_state.messages.append(("AI", ai_response))

for sender, message in st.session_state.messages:
    if sender == "You":
        st.markdown(f"**🧑 {sender}:** {message}")
    else:
        st.markdown(f"**🤖 {sender}:** {message}")

# ---------------- LOAD CSV DATA ----------------
st.divider()
st.subheader("📊 Chatbot Analytics Dashboard")

try:
    df = pd.read_csv("futuristic_chatbot_data.csv")
    st.dataframe(df)

    avg_time = df["Response_Time_ms"].mean()
    st.metric("Average Response Time (ms)", round(avg_time, 2))
    st.metric("Total Conversations", len(df))

    st.line_chart(df["Response_Time_ms"])

except:
    st.warning("CSV file not found. Please upload or create the file.")

# ---------------- RANDOM DATA VISUALIZATION ----------------
st.divider()
st.subheader("📈 Interactive Data Visualization")

random_df = pd.DataFrame(np.random.randn(data_size, 2), columns=["X Axis", "Y Axis"])

if chart_type == "Line Chart":
    st.line_chart(random_df)
else:
    st.bar_chart(random_df)

# ---------------- FILE UPLOAD FEATURE ----------------
st.divider()
st.subheader("📂 Upload Your CSV File")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:
    data = pd.read_csv(uploaded_file)
    st.write("Preview of Uploaded Data:")
    st.dataframe(data)
    st.line_chart(data)

# ---------------- METRICS SECTION ----------------
st.divider()
st.subheader("📊 Live Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Users Online", np.random.randint(50, 200))
col2.metric("AI Responses", len(st.session_state.messages))
col3.metric("System Load", f"{np.random.randint(10, 90)}%")

# ---------------- MEDIA SECTION ----------------
st.divider()
st.subheader("🎬 Media Section")

st.image("https://images.news18.com/ibnlive/uploads/2022/04/tmkoc-16509445464x3.jpg")
st.video("https://www.youtube.com/watch?v=DeBa3OO0fPc")

st.success("🚀 Your Futuristic AI Dashboard is Running Successfully!")
