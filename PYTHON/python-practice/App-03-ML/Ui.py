
import streamlit as st
import pandas as pd
import pickle

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="EstateIQ | House Price Prediction",
    page_icon="🏡",
    layout="wide"
)

# ---------------------------------
# CUSTOM CSS
# ---------------------------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #f5f8f7, #edf4f1);
}

.block-container {
    padding-top: 2rem;
    max-width: 1150px;
}

.hero {
    background: linear-gradient(120deg, #142d35, #28645b);
    padding: 35px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 38px;
    font-weight: 750;
}

.hero p {
    color: #d5e7e0;
    font-size: 16px;
}

.section-title {
    font-size: 22px;
    font-weight: 700;
    color: #183d35;
    margin-bottom: 15px;
}

.price-card {
    background: linear-gradient(120deg, #174d3e, #27866a);
    padding: 28px;
    border-radius: 18px;
    color: white;
    text-align: center;
    margin-top: 20px;
}

.price-card h2 {
    color: white;
    font-size: 34px;
}

.price-card p {
    color: #d5eee4;
}

div.stButton > button {
    background: #17634e;
    color: white;
    border-radius: 10px;
    height: 48px;
    width: 100%;
    font-size: 16px;
    font-weight: 600;
    border: none;
}

div.stButton > button:hover {
    background: #104c3b;
    color: white;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# LOAD MODEL AND DATASET
# ---------------------------------

@st.cache_resource
def load_model():

    with open("house_price_model.pkl", "rb") as file:
        return pickle.load(file)


@st.cache_data
def load_data():

    return pd.read_csv("Bengaluru_House_Data.csv")


model = load_model()
df = load_data()


# ---------------------------------
# HEADER
# ---------------------------------
st.markdown("""
<div style="text-align:center; padding:20px 10px;">
    <h1>🏡 Sunny Properties</h1>
    <h2>Find Your Perfect Home</h2>
    <p style="font-size:18px; color:gray;">
        AI-powered Bengaluru property valuation.<br>
        Discover estimated property prices using Machine Learning.
    </p>
</div>
""", unsafe_allow_html=True)



# ---------------------------------
# PROPERTY INPUT FORM
# ---------------------------------

st.markdown(
    '<div class="section-title">🏠 Property Information</div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    col1, col2 = st.columns(2)

    area_types = sorted(
        df["area_type"].dropna().unique().tolist()
    )

    # Get unique property locations
    locations = sorted(df["location"].dropna().str.strip().unique())

    with col1:
        # Property Location dropdown
        location = st.selectbox(
            "📍 Property Location",
            locations
        )

        area_type = st.selectbox(
            "Property Area Type",
            area_types
        )

        total_sqft = st.number_input(
            "Total Area (Sq. Ft.)",
            min_value=100,
            max_value=50000,
            value=1500,
            step=100
        )

    with col2:

        bhk = st.selectbox(
            "🛏️ Bedrooms (BHK)",
            list(range(1, 11)),
            index=2
        )

        bath = st.selectbox(
            "🛁 Bathrooms",
            list(range(1, 11)),
            index=2
        )

        balcony = st.selectbox(
            "🌿 Balconies",
            list(range(0, 6)),
            index=2
        )


# ---------------------------------
# PREDICTION
# ---------------------------------

st.write("")

if st.button("✨ Predict Property Price"):

    new_house = pd.DataFrame({

        "area_type": [area_type],

        "location": [location],

        "total_sqft": [total_sqft],

        "bhk": [bhk],

        "bath": [bath],

        "balcony": [balcony]

    })

    # One-Hot Encoding
    new_house = pd.get_dummies(
        new_house,
        columns=["area_type", "location"],
        dtype=int
    )

    # Match training columns
    new_house = new_house.reindex(
        columns=model.feature_names_in_,
        fill_value=0
    )

    # Predict price
    predicted_price = model.predict(new_house)[0]

    st.success("Prediction completed successfully!")
    if predicted_price >= 100:
        price_display = f"₹ {predicted_price / 100:.2f} Crores"
    else:
        price_display = f"₹ {predicted_price:.2f} Lakhs"
    st.metric(
        label="🏡 Estimated Property Value",
        value=f"₹ {predicted_price:.2f} Lakhs"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("📍 Location", location)
    col2.metric("🏠 Configuration", f"{bhk} BHK")
    col3.metric("📐 Area", f"{total_sqft} Sq. Ft.")


# ---------------------------------
# FOOTER
# ---------------------------------

st.write("")

st.divider()

st.caption(
    "EstateIQ | Bengaluru Real Estate Price Prediction "
    "| Powered by Python, Pandas, Scikit-learn & Streamlit"
)
