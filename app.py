import streamlit as st
from loan_advisor import parse_natural_language, run_inference_engine

st.set_page_config(page_title="Loan Advisor Expert System", page_icon="🏦", layout="centered")

st.title("🏦 Loan Advisor Expert System")
st.caption("Rule-Based Forward-Chaining Demo (300 Assertions & 100 Rules)")

st.markdown("### Your input:")
sample_text = "I am a salaried employee with good income and on time payments, looking for a personal loan."
user_input = st.text_area(
    "Apni financial, employment, ya loan requirements likho:",
    value=sample_text,
    height=110,
)

if st.button("Run Expert System", type="primary"):
    cleaned_text = user_input.strip()
    if not cleaned_text:
        st.warning("Pehle koi input likho.")
    else:
        initial_assertions = parse_natural_language(cleaned_text)
        result = run_inference_engine(initial_assertions)

        st.success("Analysis Complete!")

        if isinstance(result, dict):
            advice_list = result.get("advice", [])
            fired_rules = result.get("fired_rules", [])
            final_facts = result.get("facts", initial_assertions)

            st.subheader("📌 Recommendations & Advice")
            if advice_list:
                for item in advice_list:
                    st.write(f"- {item}")
            else:
                st.info("Koi khaas advice message return nahi hua; derived facts neeche dekho.")

            with st.expander("🔎 Fired Rules & Assertions Details"):
                st.write("**Initial Assertions:**", initial_assertions)
                st.write("**Fired Rules:**", fired_rules)
                st.write("**Final Assertions:**", final_facts)
        elif isinstance(result, (tuple, list)):
            st.subheader("📊 Output")
            for idx, part in enumerate(result, 1):
                st.write(f"**Part {idx}:**", part)
        else:
            st.subheader("📊 Output")
            st.write(result)
  
