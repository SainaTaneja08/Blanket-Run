
import streamlit as st
from matching import match_donations
st.set_page_config(
    page_title="Blanket Run",
    page_icon="🧣",
    layout="wide"
)

# Temporary project storage
if "donations" not in st.session_state:
    st.session_state.donations = []

if "requests" not in st.session_state:
    st.session_state.requests = []

# DESIGN AND STYLING
st.markdown("""
<style>
.stApp {
    background-color: #E9EEF3;
    color: #172B42;
}

[data-testid="stHeader"] {
    background-color: #E9EEF3;
}

[data-testid="stSidebar"] {
    background-color: #142B45;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

h1, h2, h3, h4, p {
    color: #172B42 !important;
}

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #B8C8D8;
    border-radius: 14px;
    padding: 20px;
}

[data-testid="stMetricLabel"] {
    color: #52677D !important;
}

[data-testid="stMetricValue"] {
    color: #142B45 !important;
}

[data-testid="stForm"] {
    background-color: #F8FAFC !important;
    border: 1px solid #B8C8D8;
    border-radius: 14px;
    padding: 24px;
}

[data-testid="stWidgetLabel"] p {
    color: #172B42 !important;
    font-weight: 700 !important;
}

[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input {
    background-color: #FFFFFF !important;
    color: #172B42 !important;
    border: 2px solid #8297AC !important;
}

[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #172B42 !important;
    border: 2px solid #8297AC !important;
}

.stButton button,
.stFormSubmitButton button {
    background-color: #D97745 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
    min-height: 45px;
}

/* Custom message boxes */
.br-info {
    background-color: #FFF4E8;
    color: #183153;
    padding: 20px;
    border-radius: 12px;
    border-left: 6px solid #D97745;
    margin: 12px 0;
}

.br-success {
    background-color: #E8F5EE;
    color: #20583A;
    padding: 16px;
    border-radius: 10px;
    border-left: 5px solid #36865B;
    margin: 12px 0;
}

.br-error {
    background-color: #FCEAEA;
    color: #8B2525;
    padding: 16px;
    border-radius: 10px;
    border-left: 5px solid #C94C4C;
    margin: 12px 0;
}

hr {
    border-color: #C4D0DC !important;
}

</style>
""", unsafe_allow_html=True)


# SIDEBAR NAVIGATION
st.sidebar.title("🧣 Blanket Run")
st.sidebar.caption("Winter Relief Intelligence Platform")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    ["Dashboard", "Donate Supplies", "Request Help", "Find Matches"]
)

st.sidebar.divider()
st.sidebar.caption("Building warmer communities, together.")


# DASHBOARD
if page == "Dashboard":

    st.title("Winter Relief Dashboard")

    st.write(
        "Connecting available winter supplies with "
        "people who need warmth."
    )

    total_donations = len(st.session_state.donations)
    total_requests = len(st.session_state.requests)

    col1, col2, col3 = st.columns(3)

    col1.metric("🎁 Donations Registered", total_donations)
    col2.metric("🏠 Shelter Requests", total_requests)
    col3.metric("🤝 Deliveries Completed", 0)

    st.divider()

    st.subheader("Welcome to Blanket Run")

    st.markdown("""
    <div class="br-info">
        Our mission is to help communities coordinate blankets,
        jackets and other winter essentials, connecting donations
        with people who need warmth.
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Recent Activity")

    if st.session_state.donations:
        st.write("Recent donations")

        for donation in st.session_state.donations[-5:]:
            st.write(
                f"🎁 {donation['item']} — "
                f"{donation['quantity']} units"
            )
    else:
        st.caption("No donations registered yet.")

    if st.session_state.requests:
        st.write("Recent requests")

        for request in st.session_state.requests[-5:]:
            st.write(
                f"🏠 {request['shelter']} — "
                f"{request['item']} "
                f"({request['quantity']} needed)"
            )
    else:
        st.caption("No shelter requests registered yet.")


# DONATION PAGE
elif page == "Donate Supplies":

    st.title("🎁 Donate Winter Supplies")

    st.write("Register winter essentials available for donation.")

    with st.form("donation_form"):

        donor = st.text_input("Donor or organisation name")

        item = st.selectbox(
            "Choose supply",
            ["Blankets", "Jackets", "Sweaters", "Gloves", "Other"]
        )

        quantity = st.number_input(
            "Quantity available",
            min_value=1,
            step=1
        )

        location = st.text_input("Pickup location")

        submitted = st.form_submit_button("Register Donation")

        if submitted:

            if donor.strip() and location.strip():

                st.session_state.donations.append({
                    "donor": donor.strip(),
                    "item": item,
                    "quantity": quantity,
                    "location": location.strip()
                })

                st.markdown("""
                <div class="br-success">
                    <b>Donation registered successfully!</b><br>
                    Thank you for helping someone stay warm.
                </div>
                """, unsafe_allow_html=True)

            else:

                st.markdown("""
                <div class="br-error">
                    Please enter the donor name and pickup location.
                </div>
                """, unsafe_allow_html=True)


# REQUEST HELP PAGE
elif page == "Request Help":

    st.title("🏠 Request Winter Supplies")

    st.write(
        "Register supplies needed by your shelter or organisation."
    )

    with st.form("request_form"):

        shelter = st.text_input("Shelter or organisation name")

        item = st.selectbox(
            "Supply required",
            ["Blankets", "Jackets", "Sweaters", "Gloves", "Other"]
        )

        quantity = st.number_input(
            "Quantity needed",
            min_value=1,
            step=1
        )

        location = st.text_input("Shelter location")

        urgency = st.selectbox(
            "Urgency",
            ["High", "Medium", "Low"]
        )

        submitted = st.form_submit_button("Submit Request")

        if submitted:

            if shelter.strip() and location.strip():

                st.session_state.requests.append({
                    "shelter": shelter.strip(),
                    "item": item,
                    "quantity": quantity,
                    "location": location.strip(),
                    "urgency": urgency
                })

                st.markdown("""
                <div class="br-success">
                    <b>Request submitted successfully!</b><br>
                    Your winter supply request has been registered.
                </div>
                """, unsafe_allow_html=True)

            else:

                st.markdown("""
                <div class="br-error">
                    Please enter the shelter name and location.
                </div>
                """, unsafe_allow_html=True)


# FIND MATCHES PAGE

elif page == "Find Matches":

    st.title("🤝 Intelligent Donation Matching")

    st.write(
        "Find available winter supplies for shelters "
        "based on their needs and urgency."
    )

    matches = match_donations(
        st.session_state.donations,
        st.session_state.requests
    )
    
    if matches:
        st.subheader("Suggested Matches")

        for match in matches:
            with st.container(border=True):
                st.markdown(f"### 🏠 {match['shelter']}")

                st.write(f"🤝 Donor: {match['donor']}")
                st.write(f"🧣 Supply: {match['item']}")
                st.write(f"📦 Quantity matched: {match['quantity']}")
                st.write(f"🚨 Urgency: {match['urgency']}")

    else:
        st.info("No matching donations found yet.")

# FOOTER
st.divider()
st.caption("Blanket Run | Technology for winter relief.")
