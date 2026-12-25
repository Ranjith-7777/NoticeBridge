import os
import streamlit as st
from noticebridge import LANGUAGES, translate_notice
st.set_page_config(page_title="NoticeBridge", page_icon="📄", layout="wide")
st.title("NoticeBridge")
st.caption("Understand student notices in your own language • Sarvam Mayura")
st.info("Paste a non-sensitive notice. Your text is sent to Sarvam for translation. Keep the original as the source of truth.")
key = st.text_input("Sarvam API key", type="password", value=os.environ.get("SARVAM_API_KEY", ""))
notice = st.text_area("Notice", value="The library will be closed on 26 December. Please return borrowed books before 4 PM.", height=160)
language = st.selectbox("Translate into", list(LANGUAGES))
if st.button("Translate notice", type="primary"):
    try:
        rows = translate_notice(notice, LANGUAGES[language], key)
        for row in rows:
            left,right=st.columns(2)
            left.write(row["source"])
            right.write(row["translation"])
            if row["missing_links"]:
                st.warning("Check original links: " + ", ".join(row["missing_links"]))
        st.caption("Machine translation can change dates or details; verify against the original.")
    except Exception as e:
        st.error(f"Translation could not be completed ({type(e).__name__}). Check your key, input and connectivity.")
