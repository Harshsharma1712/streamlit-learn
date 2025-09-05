import streamlit as st

st.title("Chai Taste Poll")

col1, col2 = st.columns(2)

with col1:
    st.header("Masala Cahi")
    st.image("https://masalaandchai.com/wp-content/uploads/2021/07/Masala-Chai-Featured.jpg", width=100)
    vote1 = st.button("Vote Masala Chai")

with col2:
    st.header("Adrak Cahi")
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS6h7SrY_vYWyfLxtPxTUN_RBPvkGkzjVTrug&s", width=100)
    vote2 = st.button("Vote Adrak Chai")
    

if vote1:
    st.success("Thanks for voting Masala Chai")
elif vote2:
    st.success("Thanks for voting Adrak Chai")


name = st.sidebar.text_input("Enter Your Name")
tea = st.sidebar.selectbox(
    "Choose your chai",
    ["Masala", "Adrak", "Keasr"]
)

st.write(f"Welcom {name} and your {tea} chai is getting ready")

with st.expander("Show Cahi making instruction"):
    st.write("1. Boil Water")

