import streamlit as st
import loan_advisor
from loan_advisor import BASE_ASSERTIONS, parse_natural_language, run_inference_engine

st.set_page_config(page_title="Loan Advisor Expert System", page_icon="🏦", layout="centered")

st.title("🏦 Loan Advisor Expert System")
st.caption("Rule-Based Forward-Chaining Demo (300 Assertions & 100 Rules)")

default_input = "I am a salaried employee with good income and on time payments, looking for a personal loan."
user_input = st.text_area(
    "Apni financial, employment, ya loan requirements likho:",
    value=default_input,
    height=110,
)

if st.button("Run Expert System", type="primary"):
    text = user_input.strip()
    if not text:
        st.warning("Pehle koi input likho.")
    else:
        try:
            facts = parse_natural_language(text)
            rules_list = getattr(loan_advisor, "RULES", [])

            try:
                result = run_inference_engine(facts)
            except TypeError:
                result = run_inference_engine(facts, rules_list)

            st.success("Analysis Complete!")

            advices = []
            fired_rules = []
            final_facts = facts

            if isinstance(result, dict):
                advices = result.get("advices") or result.get("advice") or []
                fired_rules = result.get("fired_rules") or result.get("rules_fired") or []
                final_facts = result.get("active_facts") or result.get("facts") or facts
            elif isinstance(result, (list, tuple)) and len(result) >= 2:
                final_facts, fired_rules = result[0], result[1]
                if len(result) >= 3:
                    advices = result[2]

            st.subheader("📌 Expert Loan Advice")
            if advices:
                for item in advices:
                    st.write(f"- {item}")
            else:
                st.info("Please provide more details about income, employment, or loan type.")

            with st.expander("🔎 Initial Assertions, Fired Rules & Final Facts"):
                st.write("**Initial Matched Assertions:**")
                for aid in sorted(facts):
                    desc = BASE_ASSERTIONS.get(aid, "") if isinstance(BASE_ASSERTIONS, dict) else ""
                    st.write(f"- `{aid}`: {desc}" if desc else f"- `{aid}`")

                st.write("**Fired Rules:**", fired_rules)
                st.write(
                    "**Final Assertions:**",
                    sorted(final_facts) if isinstance(final_facts, (set, list, tuple)) else final_facts,
                )

        except Exception as e:
            st.error(f"Error: {type(e).__name__}: {e}")
            
