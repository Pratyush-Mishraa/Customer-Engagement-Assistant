import streamlit as st

from frontend.utils.ui import customer_picker, get_c

c = get_c()
st.title("Policy Chat (RAG)")
st.caption("Answers use only the selected customer's verified decision evidence plus retrieved policy excerpts. "
           "Policies explain decisions; they never override the deterministic rules.")

cid = customer_picker(c, "qa")
SAMPLES = [
    "Why was this customer classified as LOYAL?",
    "Is this customer eligible for a loyalty offer?",
    "Why was a promotional email blocked?",
    "What communication tone should be used?",
    "Can this customer receive an engagement offer?",
    "Why is this customer receiving a payment reminder?",
    "Which policy supports this decision?",
]
sample = st.selectbox("Example questions", [""] + SAMPLES)
question = st.text_input("Ask a question about this customer", value=sample)
history = st.session_state.setdefault("qa_history", [])

if cid and st.button("Ask", type="primary") and question.strip():
    with st.spinner("Retrieving policy evidence ..."):
        ans = c.policy_qa.answer(cid, question)
    history.insert(0, ans)

for ans in history[:10]:
    with st.container(border=True):
        st.markdown(f"**{ans.customer_id} · Q:** {ans.question}")
        if ans.insufficient_evidence:
            st.warning(ans.answer)
        else:
            st.markdown(ans.answer)
        st.caption(f"Answer mode: {ans.mode}" + (f" ({ans.model_name})" if ans.model_name else ""))
        for s in ans.sources:
            with st.expander(f"📄 {s.doc_name} - {s.section} (v{s.version}, score {s.score})"):
                st.write(s.excerpt)
if history and st.button("Clear history"):
    st.session_state["qa_history"] = []
    st.rerun()
