import random

import streamlit as st

st.title("중앙고 오늘의 점심 & 행운 룰렛")
mood = st.radio("오늘 기분은?", ["피곤함", "보통", "최고"])

menus = ["된장찌개", "돈까스", "제육볶음", "불고기", "비빔밥", "라면", "치킨", "피자"]
cheers = ["오늘도 잘하고 있어!", "맛있는 점심 먹고 힘내!", "행운이 함께하길!"]
colors = ["빨강", "파랑", "노랑", "초록", "보라"]

if st.button("오늘의 추천 뽑기!"):
    cards = [
        ("오늘의 메뉴", random.choice(menus)),
        ("오늘의 응원", random.choice(cheers)),
        ("행운의 색깔", random.choice(colors)),
    ]
    for column, (title, result) in zip(st.columns(3), cards):
        with column:
            with st.container(border=True):
                st.subheader(title)
                st.write(result)
    st.balloons()
