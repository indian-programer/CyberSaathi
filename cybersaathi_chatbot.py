import streamlit as st


# Chat mode
else:
st.subheader("চ্যাট — আপনার প্রশ্ন এখানে লিখুন")


# Show conversation
def show_history():
for role, msg, ts in st.session_state.history:
time_str = ts
if role == "user":
st.markdown(f"**আপনি — {time_str}**: {msg}")
else:
st.markdown(f"**CyberSaathi — {time_str}**: {msg}")


show_history()


user_input = st.text_input("আপনার প্রশ্ন লিখুন...")
submit = st.button("Send")


if submit and user_input.strip():
ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
st.session_state.history.append(("user", user_input, ts))


bot_resp = generate_bot_response(user_input)
ts2 = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
st.session_state.history.append(("bot", bot_resp, ts2))


# Rerun to show updated history
st.experimental_rerun()


# Quick example buttons
st.markdown("---")
st.markdown("**Quick examples:**")
col1, col2, col3 = st.columns(3)
if col1.button("পাসওয়ার্ড কিভাবে বানাব"):
st.session_state.history.append(("user", "How to create a strong password?", datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
st.session_state.history.append(("bot", generate_bot_response("How to create a strong password?"), datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
st.experimental_rerun()
if col2.button("ফিশিং ইমেইল চিনতে পারি কীভাবে"):
q = "How to recognize phishing emails?"
st.session_state.history.append(("user", q, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
st.session_state.history.append(("bot", generate_bot_response(q), datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
st.experimental_rerun()
if col3.button("আমার একাউন্ট হ্যাক হয়েছে"):
q = "What should I do if my account is hacked?"
st.session_state.history.append(("user", q, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
st.session_state.history.append(("bot", generate_bot_response(q), datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
st.experimental_rerun()


st.markdown("---")
if st.session_state.history:
if st.button("Export conversation as TXT"):
text = []
for role, msg, ts in st.session_state.history:
who = "You" if role == "user" else "CyberSaathi"
text.append(f"[{ts}] {who}: {msg}")
content = "\n".join(text)
st.download_button("Download chat log", content, file_name="cybersaathi_chat.txt")


# Footer
st.markdown("---")
st.caption("এই অ্যাপটি লোকাল নির্দেশিকা ও সাধারণ নিরাপত্তা তথ্য দেয়। যদি আপনি বিশেষায়িত আইনি বা টেকনিক্যাল সহায়তা চান, স্থানীয় আইটি / নিরাপত্তা বিশেষজ্ঞদের সাথে যোগাযোগ করুন.")