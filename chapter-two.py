import streamlit as st

st.title("Chai Maker App")

if st.button("Make Chai"):
    st.success("Your chai is being brewed")

add_masala = st.checkbox("Add masala")

if add_masala:
    st.write("Masala added to your chai")

tea_types = st.radio(
    "Pick your chai base",
    ["Milk", "Honey", "Water"]
)
st.write(f"You selected {tea_types}")

falvour = st.selectbox(
    "Choose your flavour",
    ["Adrak", "Kesar", "Tulsi"]
)
st.write(f"You selected {falvour} flavour")

sugar = st.slider("Sugar TableSpoon", 0, 5, 2)  # 2 is default value 
st.write(f"Sugar tableSpoon selected: {sugar}")

cups = st.number_input("How many cups", min_value=1, max_value=10, step=1)
st.write(f"You order: {cups}")


name = st.text_input("Enter Your name")
if name:
    st.write(f"Welcome, {name}! Your chai is on the way.")

dob = st.date_input("Select your date of birth")
st.write(f"Your dob is {dob}")