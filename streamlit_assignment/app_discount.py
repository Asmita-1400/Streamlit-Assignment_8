import streamlit as st

st.title("Price Discount Calculator")

price = st.number_input("Enter Product Price", min_value=0)

discount = st.slider("Select Discount %", 0, 50)

if st.button("Calculate Discount"):

    final_price = price - (price * discount / 100)

    st.success(f"Final Price: {final_price}")

    table = [
        ["Original Price", price],
        ["Discount %", discount],
        ["Final Price", final_price]
    ]

    st.table(table)