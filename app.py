
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="DocVerify",
    page_icon="🔐",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.title {
    font-size: 36px;
    font-weight: 700;
    color: #17345c;
}
.subtitle {
    color: #64748b;
    font-size: 16px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<p class="title">🔐 DocVerify</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">AI-Powered Fake Document Screening System</p>',
    unsafe_allow_html=True
)

st.divider()

st.header("Document Verification")

st.write(
    "Upload the required files to begin the verification process."
)

# Two upload columns
col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Identity Document")

    document = st.file_uploader(
        "Upload identity document",
        type=["jpg", "jpeg", "png", "pdf"],
        key="document"
    )

    if document:
        st.success("Document uploaded successfully!")

        if document.type.startswith("image/"):
            st.image(
                document,
                caption="Uploaded Identity Document",
                use_container_width=True
            )
        else:
            st.info("PDF document uploaded successfully.")

with col2:
    st.subheader("👤 Reference Face Image")

    face = st.file_uploader(
        "Upload reference face image",
        type=["jpg", "jpeg", "png"],
        key="face"
    )

    if face:
        st.success("Reference image uploaded successfully!")

        st.image(
            face,
            caption="Uploaded Reference Image",
            use_container_width=True
        )

st.divider()

# Verification status
st.subheader("Verification Status")

if document and face:
    st.success("Both files are uploaded and ready for the next stage.")

    if st.button("Validate Uploads", type="primary"):
        st.info(
            "Upload validation successful! "
            "Backend integration is the next step."
        )

else:
    st.warning(
        "Please upload both the identity document "
        "and reference face image."
    )

st.divider()

st.caption("DocVerify | Fake Document Screening System")
