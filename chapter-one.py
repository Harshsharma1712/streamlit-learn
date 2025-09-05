import streamlit as st

# st.title("Hello Chai App")
# st.subheader("Brewd with strealmlit")
# st.text("Welcome to your first interactive app")
# st.write("Choose your fav varity of chai")

# chai = st.selectbox("Your fav chai: ", ["Massala Chai", "Lemon Tea", "Kesar Chai", "Adrak Chai"])

# st.write(f"You choose {chai}. Excellent choice")

# st.success("Your chai has been brewed")

st.title("Language Picker")

st.subheader("This is a simple language picker")

st.write("Choose your fav. programing language")

language = st.selectbox(
    "Your fav language",
    ["C++", "Python", "Java", "JavaScript"]
)

st.write("Choose your fav. FrameWork")

framework = st.selectbox(
    "Your fav framework",
    ["Next.js", "Express.js", "SpringBoot", "FastAPI"]
)

st.success(f"You choose {language} language and {framework} framework.")