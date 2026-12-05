important streamlit as st

# -----------------------------------
# RING FRAME PRODUCTION ESTIMATOR
# -----------------------------------

st.set_page_config(
    page_title="Ring Frame Production Estimator",
    page_icon="🧵",
    layout="wide"
)

# Page title
st.title("🧵 Ring Frame Production Estimator")
st.subheader("Textile Engineering Production Calculator")

st.write(
    "Calculate hourly and daily yarn production "
    "using Ring Frame machine parameters."
)

st.divider()

# Machine input section
st.header("1. Enter Machine Details")

col1, col2 = st.columns(2)

with col1:
    spindles = st.number_input(
        "Number of Spindles",
        min_value=1,
        value=400,
        step=1
    )

    spindle_speed = st.number_input(
        "Spindle Speed (RPM)",
        min_value=1,
        value=15000,
        step=500
    )

    tpi = st.number_input(
        "Twist Per Inch (TPI)",
        min_value=0.1,
        value=20.0,
        step=0.5
    )

with col2:
    yarn_count = st.number_input(
        "Yarn Count (Ne)",
        min_value=0.1,
        value=30.0,
        step=1.0
    )

    efficiency = st.slider(
        "Machine Efficiency (%)",
        min_value=1,
        max_value=100,
        value=85
    )

    working_hours = st.number_input(
        "Daily Working Hours",
        min_value=0.1,
        max_value=24.0,
        value=8.0,
        step=0.5
    )

st.divider()

# Calculation button
if st.button("Calculate Production", type="primary"):

    # Convert efficiency percentage into decimal
    efficiency_decimal = efficiency / 100

    # Ring frame production formula
    # Result is in kg per hour

    hourly_production = (
        spindles
        * spindle_speed
        * 60
        * efficiency_decimal
        * 0.453592
    ) / (
        tpi
        * 36
        * yarn_count
        * 840
    )

    # Daily production
    daily_production = hourly_production * working_hours

    # Display results
    st.success("Production Calculation Completed!")

    st.header("2. Production Results")

    result1, result2 = st.columns(2)

    with result1:
        st.metric(
            "Hourly Yarn Production",
            f"{hourly_production:.2f} kg/hr"
        )

    with result2:
        st.metric(
            "Daily Yarn Production",
            f"{daily_production:.2f} kg/day"
        )

    st.divider()

    # Machine information
    st.header("3. Machine Information")

    st.write(f"**Number of Spindles:** {spindles}")
    st.write(f"**Spindle Speed:** {spindle_speed} RPM")
    st.write(f"**Yarn Count:** {yarn_count} Ne")
    st.write(f"**TPI:** {tpi}")
    st.write(f"**Machine Efficiency:** {efficiency}%")
    st.write(f"**Working Hours:** {working_hours} hours")

    # Production chart
    st.header("4. Production Summary")

    chart_data = {
        "Production Type": [
            "Hourly Production",
            "Daily Production"
        ],
        "Production (kg)": [
            hourly_production,
            daily_production
        ]
    }

    st.bar_chart(
        chart_data,
        x="Production Type",
        y="Production (kg)"
    )

    # Responsible AI and limitations
    st.divider()

    st.header("5. Limitations & Responsible Use")

    st.info(
        "This application uses a standard textile engineering "
        "production formula. Results are estimates based on "
        "user-entered machine data. Actual production may vary "
        "due to yarn breaks, machine stoppages, waste, and "
        "operating conditions. Always verify results with "
        "actual machine production records."
    )

else:
    st.info(
        "Enter your Ring Frame machine details and "
        "click Calculate Production to view results."
    )

# Footer
st.divider()
st.caption(
    "Developed for AI234 | Textile Engineering | MUET Jamshoro"
)
