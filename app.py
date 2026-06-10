import streamlit as st

st.set_page_config(page_title="ICICI GTL Calculator", layout="centered")

st.title("ICICI GTL Calculator")

st.write("Rates are GST inclusive: 1125, 1012.50")

# INPUTS
sum_assured = st.number_input("Sum Assured", min_value=0.0, value=1000000.0, step=10000.0)
age = st.number_input("Age", min_value=0, value=0)
loan_amount = st.number_input("Loan Amount", min_value=0.0, value=0.0)

# RATE DROPDOWN
rate = st.selectbox("Rate (GST included)", ["1125", "1012.50"])
rate = float(rate)

GST_RATE = 0.18

if st.button("Calculate"):

    # Premium INCLUDING GST (Gross)
    premium_including_gst = (sum_assured * rate) / 100000

    # Premium EXCLUDING GST (Net)
    premium_excluding_gst = premium_including_gst / (1 + GST_RATE)

    st.subheader("Result")

    st.metric("Premium (Including GST)", f"{premium_including_gst:.2f}")
    st.metric("Premium (Excluding GST)", f"{premium_excluding_gst:.2f}")