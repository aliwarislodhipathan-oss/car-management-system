import streamlit as st
import pandas as pd

# Page Config
st.set_page_config(page_title="Car Management System", page_icon="🚗", layout="centered")

st.title("🚗 Car Management System")

# Initialize Session State
if "cars" not in st.session_state:
    st.session_state.cars = []

# Sidebar Menu
menu = st.sidebar.selectbox(
    "Choose Option",
    ["Add Car", "View Cars", "Search Car", "Delete Car"]
)

# Add Car
if menu == "Add Car":
    st.subheader("➕ Add New Car")

    car_name = st.text_input("Car Name")
    company = st.text_input("Company")
    model = st.text_input("Model")
    price = st.number_input("Price", min_value=0)
    color = st.text_input("Color")

    if st.button("Add Car"):
        car = {
            "Car Name": car_name,
            "Company": company,
            "Model": model,
            "Price": price,
            "Color": color
        }

        st.session_state.cars.append(car)
        st.success("Car Added Successfully!")

# View Cars
elif menu == "View Cars":
    st.subheader("📋 All Cars")

    if st.session_state.cars:
        df = pd.DataFrame(st.session_state.cars)
        st.dataframe(df, use_container_width=True)
    else:
        st.warning("No cars available.")

# Search Car
elif menu == "Search Car":
    st.subheader("🔍 Search Car")

    search_name = st.text_input("Enter Car Name")

    if st.button("Search"):
        found = False

        for car in st.session_state.cars:
            if car["Car Name"].lower() == search_name.lower():
                st.success("Car Found!")
                st.write(car)
                found = True

        if not found:
            st.error("Car Not Found")

# Delete Car
elif menu == "Delete Car":
    st.subheader("🗑️ Delete Car")

    delete_name = st.text_input("Enter Car Name to Delete")

    if st.button("Delete"):
        found = False

        for car in st.session_state.cars:
            if car["Car Name"].lower() == delete_name.lower():
                st.session_state.cars.remove(car)
                st.success("Car Deleted Successfully!")
                found = True
                break

        if not found:
            st.error("Car Not Found")