import streamlit as st
import loan_advisor
from loan_advisor import BASE_ASSERTIONS, parse_natural_language, run_inference_engine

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


def get_rules_from_module(mod):
    candidate_names = (
        "RULES", "rules", "RULE_BASE", "rule_base", "EXPERT_RULES", "expert_rules",
        "LOAN_RULES", "loan_rules", "INFERENCE_RULES", "inference_rules",
        "KNOWLEDGE_BASE", "knowledge_base", "KB", "kb"
    )
    for name in candidate_names:
        if hasattr(mod, name):
            val = getattr(mod, name)
            if isinstance(val, dict) and "rules" in val:
                return val["rules"]
            if isinstance(val, (list, tuple, dict)) and len(val) > 0:
                return val

    for attr_name in dir(mod):
        if attr_name.startswith("_"):
            continue
        val = getattr(mod, attr_name)
        if isinstance(val, list) and len(val) > 0 and isinstance(val[0], dict):
            return val
    return []


if st.button("Run Expert System", type="primary"):
    cleaned_text = user_input.strip()
    if not cleaned_text:
        st.warning("Pehle koi input likho.")
    else:
        try:
            initial_facts = parse_natural_language(cleaned_text)
            rules_data = get_rules_from_module(loan_advisor)
            result = run_inference_engine(initial_facts, rules_data)

            st.success("Analysis Complete!")

            if isinstance(result, dict):
                advice_list = result.get("advices") or result.get("advice") or []
                fired_rules = result.get("fired_rules") or result.get("rules_fired") or []
                final_facts = result.get("facts") or result.get("active_assertions") or initial_facts

                st.subheader("📌 Expert Loan Advice")
                if advice_list:
                    for item in advice_list:
                        st.write(f"- {item}")
                else:
                    st.info("Please provide more details about income, employment, or loan type.")

                with st.expander("🔎 Initial Assertions, Fired Rules & Final Facts"):
                    st.write("**Initial Matched Assertions:**")
                    if isinstance(initial_facts, (list, set, tuple, dict)):
                        for aid in sorted(initial_facts):
                            desc = BASE_ASSERTIONS.get(aid, "") if isinstance(BASE_ASSERTIONS, dict) else ""
                            st.write(f"- `{aid}`: {desc}" if desc else f"- `{aid}`")
                    else:
                        st.write(initial_facts)

                    st.write("**Fired Rules:**", fired_rules)
                    st.write("**Final Assertions:**", final_facts)
            else:
                st.subheader("📊 Output")
                st.write(result)

        except Exception as e:
            st.error(f"Error details: {type(e).__name__}: {e}")
    
