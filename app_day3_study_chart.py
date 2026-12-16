import streamlit as st

subjects = ["국어", "영어", "수학", "탐구"]

st.title("학습 시간 기록")
st.session_state.setdefault("study_times", {subject: 0 for subject in subjects})

subject = st.selectbox("과목 선택", subjects)
minutes = st.slider("공부 시간 (분)", 10, 120, 10, step=10)

if st.button("기록 추가"):
    st.session_state.study_times[subject] += minutes

total = sum(st.session_state.study_times.values())
st.metric("총 공부 시간", f"{total}분")

chart_data = {
    "과목": subjects,
    "공부 시간 (분)": [st.session_state.study_times[subject] for subject in subjects],
}
st.bar_chart(chart_data, x="과목", y="공부 시간 (분)")
