import streamlit as st
from loan_advisor import BASE_ASSERTIONS, RULES, parse_natural_language, run_inference_engine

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
        try:
            initial_facts = parse_natural_language(cleaned_text)
            result = run_inference_engine(initial_facts, RULES)

            st.success("Analysis Complete!")

            if isinstance(result, dict):
                advice_list = result.get("advices") or result.get("advice") or []
                fired_rules = result.get("fired_rules") or result.get("rules_fired") or []
                final_facts = result.get("active_facts") or result.get("facts") or initial_facts

                st.subheader("📌 Expert Loan Advice")
                if advice_list:
                    for item in advice_list:
                        st.write(f"- {item}")
                else:
                    st.info("Please provide more details about income, employment, or loan type.")

                with st.expander("🔎 Initial Assertions, Fired Rules & Final Facts"):
                    st.write("**Initial Matched Assertions:**")
                    for aid in sorted(initial_facts):
                        desc = BASE_ASSERTIONS.get(aid, "")
                        st.write(f"- `{aid}`: {desc}" if desc else f"- `{aid}`")

                    st.write("**Fired Rules:**", fired_rules)
                    st.write("**Final Assertions:**", sorted(final_facts) if isinstance(final_facts, (set, list, tuple)) else final_facts)
            else:
                st.subheader("📊 Output")
                st.write(result)

        except Exception as e:
            st.error(f"Error details: {type(e).__name__}: {e}")
                
