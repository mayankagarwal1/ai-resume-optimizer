import streamlit as st
from chains import final_chain

st.set_page_config(page_title="AI Resume Optimizer")

st.title("AI Resume Optimizer")
st.caption("Learn LangChain Chains by building a real app")

resume = st.text_area(
    "Paste Resume",
    height=250
)

jd = st.text_area(
    "Paste Job Description",
    height=250
)

if st.button("Analyze Resume"):

    if not resume or not jd:
        st.warning("Please fill both fields.")
        st.stop()

    with st.spinner("Running AI chains..."):
        result = final_chain.invoke({
            "resume": resume,
            "jd": jd
        })


    st.subheader("Final Report")
    st.write(result)
    st.success("Analysis complete.")