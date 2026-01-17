import streamlit as st

st.title("Configure your Tea...")
st.subheader("Powered by ITC")
st.text("in association with Dolly")



#No. of Cups 
cups = st.number_input("How many cups: ", min_value=1, max_value=10, step=1)
st.write(f"No. of cups selected : {cups}")

#Select Base i.e. Dropdown
base = st.selectbox("What base would you like to prefer", ["Milk", "Water", "Milk + Water", "Soya Milk", "Almond Milk"])
st.write(f"Excellent Choice : {base}")

#Optional to add Secret Masala i.e. checkbox
masala = st.checkbox("Add our secret Masala")
if masala:
    st.write("Masala added to your cup(s)")

#Select the type of Cup i.e. Radio Button
cup_type = st.radio("Select the type of the cup ", ["Regular Glass from Tapri", "Classic Cup with Saucer", "Antique Porcelain"])
st.write(f"Click your picture with our : {cup_type}")

#Select other optional & additional ingredients i.e. check box
add_ing = st.multiselect("Add additional flavours", ["Ginger", "Tulsi", "Cardamom", "Black Pepper"])
st.write(f"You have selected : {add_ing}")

#Sugar i.e. slider
sugar = st.slider("How many spoon of sugar you needed", 0, 5, 2)
st.write(f"Sugar : {sugar} Spoons")

name = st.text_input("Enter your name: ")
dob = st.date_input("Register your DoB for a free chai")

if st.button("Save"):
    st.success("Your Chai configuration has been saved...")

    
    if name:
        st.write(f"Order received for : {name}")
        st.write(f"Your DoB is : {dob}")