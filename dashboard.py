import streamlit as st
import pandas as pd

from email_generator import generate_email
from file_manager import save_email
from campaign_report import (
    initialize_report,
    log_campaign
)

# -------------------------------------------------------
# Page Config
# -------------------------------------------------------

st.set_page_config(
    page_title="AI Outreach Campaign",
    page_icon="📨",
    layout="wide"
)

# -------------------------------------------------------
# Custom CSS
# -------------------------------------------------------

st.markdown("""
<style>

#MainMenu{
visibility:hidden;
}

footer{
visibility:hidden;
}

header{
visibility:hidden;
}

.stApp{
background:#0F172A;
}

.block-container{
padding-top:2rem;
padding-bottom:2rem;
padding-left:3rem;
padding-right:3rem;
}

.hero{
padding:10px 0px;
}

.hero-title{
font-size:44px;
font-weight:700;
color:white;
margin-bottom:0px;
}

.hero-subtitle{
font-size:18px;
color:#94A3B8;
margin-bottom:25px;
}

.metric-card{
background:#1E293B;
padding:22px;
border-radius:18px;
text-align:center;
border:1px solid #334155;
box-shadow:0px 8px 18px rgba(0,0,0,.25);
}

.metric-title{
font-size:16px;
color:#94A3B8;
}

.metric-value{
font-size:34px;
font-weight:bold;
color:white;
margin-top:8px;
}

.section-title{
font-size:26px;
font-weight:bold;
margin-top:20px;
margin-bottom:15px;
}

.upload-box{
background:#1E293B;
padding:18px;
border-radius:16px;
border:1px solid #334155;
margin-bottom:25px;
}

.email-card{
background:#1E293B;
padding:20px;
border-radius:18px;
border:1px solid #334155;
margin-top:20px;
margin-bottom:25px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------------------------------
# Sidebar
# -------------------------------------------------------

with st.sidebar:

    st.title("📨 AI Outreach")

    st.success("🤖 Powered by Groq")

    st.markdown("---")

    st.subheader("Features")

    st.write("✅ CSV Upload")
    st.write("✅ AI Email Generation")
    st.write("✅ Campaign Report")
    st.write("✅ Save Emails")
    st.write("✅ Dark Dashboard")

    st.markdown("---")

    st.info(
        "Upload your leads and generate AI-powered outreach emails."
    )

# -------------------------------------------------------
# Hero
# -------------------------------------------------------

st.markdown("""
<div class="hero">

<div class="hero-title">
📨 AI Outreach Campaign
</div>

<div class="hero-subtitle">
Generate personalized outreach emails using Groq AI.
</div>

</div>
""", unsafe_allow_html=True)

# -------------------------------------------------------
# Upload
# -------------------------------------------------------

st.markdown(
'<div class="section-title">📂 Upload Leads CSV</div>',
unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
    "",
    type=["csv"]
)

# -------------------------------------------------------
# CSV Loaded
# -------------------------------------------------------

if uploaded_file:

    leads = pd.read_csv(uploaded_file)

    st.success("CSV Uploaded Successfully!")

    # ---------------------------------------------
    # Dashboard Cards
    # ---------------------------------------------

    col1,col2,col3,col4 = st.columns(4)

    with col1:

        st.markdown(f"""

<div class="metric-card">

<div class="metric-title">

Total Leads

</div>

<div class="metric-value">

{len(leads)}

</div>

</div>

""", unsafe_allow_html=True)

    with col2:

        st.markdown("""

<div class="metric-card">

<div class="metric-title">

Generated

</div>

<div class="metric-value">

0

</div>

</div>

""", unsafe_allow_html=True)

    with col3:

        st.markdown("""

<div class="metric-card">

<div class="metric-title">

Saved

</div>

<div class="metric-value">

0

</div>

</div>

""", unsafe_allow_html=True)

    with col4:

        st.markdown("""

<div class="metric-card">

<div class="metric-title">

Success Rate

</div>

<div class="metric-value">

0%

</div>

</div>

""", unsafe_allow_html=True)

    st.divider()

    # ---------------------------------------------
    # Lead Preview
    # ---------------------------------------------

    st.markdown(
    '<div class="section-title">📋 Lead Preview</div>',
    unsafe_allow_html=True
    )

    st.dataframe(
        leads,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ---------------------------------------------
    # Generate Button
    # ---------------------------------------------

    left,center,right = st.columns([1,2,1])

    with center:

        generate = st.button(
            "🚀 Generate Campaign",
            use_container_width=True,
            type="primary"
        )



    if generate:
        initialize_report()

        generated_count = 0
        saved_count = 0
        failed_count = 0

        progress_bar = st.progress(0)

        status_placeholder = st.empty()

        st.divider()

        st.markdown(
            '<div class="section-title">📧 Generated Emails</div>',
            unsafe_allow_html=True
        )

        for index, lead in leads.iterrows():

            status_placeholder.info(
                f"Generating email for {lead['Company']}..."
            )

            try:

                # -----------------------------
                # Generate AI Email
                # -----------------------------

                subject, body = generate_email(lead)

                generated_count += 1

                # -----------------------------
                # Save Initial Email
                # -----------------------------

                filepath = save_email(
                    lead,
                    subject,
                    body
                )

                saved_count += 1

                # -----------------------------
                # Campaign Report
                # -----------------------------

                log_campaign(
                    lead,
                    subject,
                    "Generated",
                    filepath
                )

                # -----------------------------
                # Email Card
                # -----------------------------

                st.markdown(
                    '<div class="email-card">',
                    unsafe_allow_html=True
                )

                info_col, email_col = st.columns([1,2])

                # -----------------------------
                # Lead Details
                # -----------------------------

                with info_col:

                    st.markdown("### 🏢 Lead Details")

                    st.write("**👤 Name**")
                    st.write(lead["Name"])

                    st.write("**🏢 Company**")
                    st.write(lead["Company"])

                    st.write("**📧 Email**")
                    st.write(lead["Email"])

                    if "Industry" in leads.columns:

                        st.write("**🏷 Industry**")
                        st.write(lead["Industry"])

                    st.success("AI Generated")

                # -----------------------------
                # Email Editor
                # -----------------------------

                with email_col:

                    edited_subject = st.text_input(
                        "Subject",
                        value=subject,
                        key=f"subject_{index}"
                    )

                    edited_body = st.text_area(
                        "Email Body",
                        value=body,
                        height=250,
                        key=f"body_{index}"
                    )

                    button1, button2 = st.columns(2)

                    with button1:

                        if st.button(
                            "💾 Save Changes",
                            key=f"save_{index}",
                            use_container_width=True
                        ):

                            filepath = save_email(
                                lead,
                                edited_subject,
                                edited_body
                            )

                            st.success(
                                "Changes saved successfully!"
                            )

                    with button2:

                        st.button(
                            "📤 Send Email",
                            disabled=True,
                            key=f"send_{index}",
                            use_container_width=True
                        )

                    st.caption(f"📁 {filepath}")

                st.markdown(
                    "</div>",
                    unsafe_allow_html=True
                )

            except Exception as e:

                failed_count += 1

                log_campaign(
                    lead,
                    "",
                    "Failed",
                    ""
                )

                st.error(
                    f"❌ Error generating email for {lead['Name']}"
                )

                with st.expander("View Error Details"):

                    st.code(str(e))

            # -----------------------------
            # Update Progress
            # -----------------------------

            progress_bar.progress(
                (index + 1) / len(leads)
            )

        # -----------------------------
        # Completion
        # -----------------------------

        status_placeholder.success(
            "🎉 Campaign completed successfully!"
        )

        st.balloons()

        st.divider()

        # -----------------------------
        # Final Summary
        # -----------------------------

        st.subheader("📊 Campaign Summary")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Generated",
            generated_count
        )

        c2.metric(
            "Saved",
            saved_count
        )

        c3.metric(
            "Failed",
            failed_count
        )

        st.divider()

        # -----------------------------
        # Download Report
        # -----------------------------

        try:

            with open(
                "output/campaign_report.csv",
                "rb"
            ) as file:

                st.download_button(
                    label="📥 Download Campaign Report",
                    data=file,
                    file_name="campaign_report.csv",
                    mime="text/csv",
                    use_container_width=True
                )

        except FileNotFoundError:

            st.warning(
                "Campaign report not found."
            )