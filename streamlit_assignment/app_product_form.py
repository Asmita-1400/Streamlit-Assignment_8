import streamlit as st

st.title("Product Entry Form")

st.sidebar.header("Enter Product Details")

product_name = st.sidebar.text_input("Product Name")

category = st.sidebar.selectbox(
    "Category",
    ["Electronics", "Clothing", "Food", "Books", "Other"]
)

price = st.sidebar.number_input("Price", min_value=0)

if st.sidebar.button("Add Product"):

    st.success("Product Added Successfully!")

    st.write("### Product Details")

    st.write("Name:", product_name)
    st.write("Category:", category)
    st.write("Price:", price)