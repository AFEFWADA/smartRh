import streamlit as st

from data.mock_data import GROUP_A, GROUP_B, AVAILABLE_BUDGET
from services.ai_intent import detect_intent_ai
from services.availability import analyze_group
from services.budget import check_budget
from services.ocr import extract_text

st.set_page_config(page_title="SmartHR", layout="centered")

st.title("🤖 SmartHR – Intelligent HR Decision Agent (POC)")

# Chatbot 
st.subheader("💬 RH Chatbot")

message = st.text_area(
    "Enter your HR request:",
    "Je souhaite organiser un dîner d'équipe et une activité karting le jeudi 5 février après-midi."
)

if st.button("Run SmartHR Analysis"):
    intent = detect_intent_ai(message)
    st.write(" Detected intent:", intent)

    if intent == "TEAM_BUILDING":
        st.success(" Team Building request detected")

        #  Group A 
        st.subheader("👥 Group A Availability")
        a_available, a_unavailable, a_valid = analyze_group(GROUP_A)
        st.write("Available:", [e["name"] for e in a_available])
        st.write("Not available:", [e["name"] for e in a_unavailable])

        required_budget_a, budget_ok_a = check_budget(len(a_available))
        st.write(f"Group A required budget: {required_budget_a} €")
        st.write(f"Available budget: {AVAILABLE_BUDGET} €")
        if budget_ok_a:
            st.success(" Budget sufficient for Group A")
        else:
            st.error(" Budget NOT sufficient for Group A")

        # Group B 
        st.subheader("👥 Group B Availability")
        b_available, b_unavailable, b_valid = analyze_group(GROUP_B)
        st.write("Available:", [e["name"] for e in b_available])
        st.write("Not available:", [e["name"] for e in b_unavailable])

        required_budget_b, budget_ok_b = check_budget(len(b_available))
        st.write(f"Group B required budget: {required_budget_b} €")
        st.write(f"Available budget: {AVAILABLE_BUDGET} €")
        if budget_ok_b:
            st.success(" Budget sufficient for Group B")
        else:
            st.error(" Budget NOT sufficient for Group B")

        #  Decision 
        st.subheader("✅ SmartHR Decision")

        if a_valid and budget_ok_a:
            st.success(
                f"Group A is suitable for the event. "
                f"Unavailable members: {[e['name'] for e in a_unavailable]}"
            )
        else:
            st.warning("Group A cannot attend due to availability or budget constraints.")

        if b_valid and budget_ok_b:
            st.success(
                f"Group B is suitable for the event. "
                f"Unavailable members: {[e['name'] for e in b_unavailable]}"
            )
        else:
            st.warning("Group B cannot attend due to availability or budget constraints.")

        # ----- Recommended Group (fewest unavailable members) -----
        st.subheader(" Recommended Group")

        valid_groups = []
        if a_valid and budget_ok_a:
            valid_groups.append(("Group A", a_unavailable))
        if b_valid and budget_ok_b:
            valid_groups.append(("Group B", b_unavailable))

        if not valid_groups:
            st.warning("No group fully meets constraints. Manager review required.")
        else:
            recommended_group = min(valid_groups, key=lambda x: len(x[1]))
            group_name, unavailable_members = recommended_group
            st.success(
                f"Recommend organizing the event with {group_name}. "
                f"Number of unavailable members: {len(unavailable_members)} "
                f"({unavailable_members})"
            )

    else:
        st.warning("❌ Request not recognized as a Team Building request.")

# -----------------------------
# OCR Section
# -----------------------------
st.divider()
st.subheader("📄 OCR – HR Document Text Extraction")

uploaded_file = st.file_uploader(
    "Upload an HR document image (PNG, JPG, JPEG)",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file:
    with open("temp_ocr.png", "wb") as f:
        f.write(uploaded_file.getbuffer())

    extracted_text = extract_text("temp_ocr.png")
    st.text_area("📝 Extracted Text", extracted_text, height=250)
