import html
import math
import random

import streamlit as st


st.set_page_config(
    page_title="오늘의 랜덤 놀이터",
    page_icon="🎈",
    layout="centered",
    initial_sidebar_state="collapsed",
)

COLORS = ["#ff8fab", "#ffbe76", "#ffe66d", "#8ce0b5", "#7bdff2", "#b8a1ff", "#ffb3c6", "#9be7e2"]
MODES = ["🎡 룰렛", "🃏 제비뽑기", "🪜 사다리 타기"]


st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(ellipse at 4% 5%, #fff0f5 0, transparent 30%),
            radial-gradient(ellipse at 96% 12%, #e8faff 0, transparent 28%),
            #fffdf8;
    }
    .block-container { max-width: 900px; padding-top: 2rem; padding-bottom: 4rem; }
    h1, h2, h3 { color: #382d48; }
    div[data-testid="stTextArea"] textarea {
        border: 1.5px solid #eadff0; border-radius: 16px; background: #fff;
    }
    div.stButton > button {
        min-height: 2.8rem; border: 0; border-radius: 14px;
        background: linear-gradient(110deg, #ff9fbd, #ffca88);
        color: #392d47; font-weight: 700;
    }
    div.stButton > button:hover { border: 0; color: #251b32; filter: brightness(1.03); }
    div[role="radiogroup"] { gap: .5rem; }
    div[role="radiogroup"] label {
        border: 1px solid #eee3f1; background: #fff; padding: .55rem .85rem;
        border-radius: 14px;
    }
    .hero {
        padding: 1.5rem 1.6rem; margin-bottom: 1.25rem;
        border: 1px solid #f3e7ed; border-radius: 24px;
        background: rgba(255,255,255,.82); box-shadow: 0 12px 35px #60456b0c;
    }
    .hero .eyebrow { margin: 0 0 .35rem; color: #a76f91; font-weight: 700; font-size: .9rem; }
    .hero h1 { margin: 0; font-size: clamp(1.8rem, 5vw, 2.5rem); }
    .hero .subtitle { margin: .55rem 0 0; color: #766b7f; }
    .helper { color: #81758b; font-size: .92rem; }
    .wheel-result { text-align: center; padding: .55rem 0 .4rem; }
    .wheel-result .label { color: #8c7893; font-size: 1rem; margin-bottom: .15rem; }
    .wheel-result .winner { color: #473356; font-size: clamp(1.8rem, 6vw, 2.7rem); font-weight: 800; }
    @keyframes reveal { to { opacity: 1; transform: translateY(0); } }
    @media (max-width: 640px) {
        .block-container { padding: 1rem .85rem 2.5rem; }
        .hero { padding: 1.2rem; }
        div[role="radiogroup"] { flex-wrap: wrap; }
    }
    </style>
    <div class="hero">
      <p class="eyebrow">🎈 고민될 땐 랜덤하게!</p>
      <h1>오늘의 랜덤 놀이터</h1>
      <p class="subtitle">룰렛, 제비뽑기, 사다리 타기로 공평하고 즐겁게 골라봐요.</p>
    </div>
    """,
    unsafe_allow_html=True,
)


def parse_items(text):
    return [line.strip() for line in text.splitlines() if line.strip()]


def polar_point(cx, cy, radius, angle_degrees):
    angle = math.radians(angle_degrees)
    return cx + radius * math.sin(angle), cy - radius * math.cos(angle)


def make_wheel_svg(items, winner_index, spin_number):
    cx = cy = 210
    radius = 196
    paths = []
    labels = []
    count = len(items)
    for index, item in enumerate(items):
        start = index * 360 / count
        end = (index + 1) * 360 / count
        x1, y1 = polar_point(cx, cy, radius, start)
        x2, y2 = polar_point(cx, cy, radius, end)
        large_arc = 1 if end - start > 180 else 0
        paths.append(
            f'<path d="M {cx} {cy} L {x1:.2f} {y1:.2f} '
            f'A {radius} {radius} 0 {large_arc} 1 {x2:.2f} {y2:.2f} Z" '
            f'fill="{COLORS[index % len(COLORS)]}" stroke="#fff" stroke-width="2"/>'
        )
        middle = (start + end) / 2
        tx, ty = polar_point(cx, cy, radius * 0.64, middle)
        label = item if len(item) <= 15 else item[:14] + "…"
        font_size = max(10, min(15, 110 / count))
        labels.append(
            f'<text x="{tx:.2f}" y="{ty:.2f}" text-anchor="middle" '
            f'dominant-baseline="middle" transform="rotate({middle:.2f} {tx:.2f} {ty:.2f})" '
            f'font-size="{font_size:.1f}" font-weight="700" fill="#382d48">'
            f'{html.escape(label)}</text>'
        )

    rotation = 360 * 7 - (winner_index + 0.5) * 360 / count
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="420" '
        f'viewBox="0 0 420 420" data-spin="{spin_number}" role="img" aria-label="알록달록한 룰렛" '
        f'style="width:min(100%,420px);height:auto;overflow:visible;'
        f'animation:spin 5s cubic-bezier(.12,.7,.08,1) forwards">'
        f'{"".join(paths)}{"".join(labels)}'
        f'<circle cx="{cx}" cy="{cy}" r="22" fill="#fff" stroke="#f1d8e5" stroke-width="4"/>'
        f'</svg>'
    )
    return f"""
    <style>
      * {{ box-sizing: border-box; }}
      @keyframes spin {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate({rotation:.2f}deg); }} }}
      .wheel-wrap {{ position: relative; width: min(100%, 420px); margin: 8px auto 0; }}
      .pointer {{ position:absolute; z-index:2; left:50%; top:-2px; transform:translateX(-50%);
                  width:0;height:0;border-left:17px solid transparent;border-right:17px solid transparent;
                  border-top:30px solid #7451a6; filter:drop-shadow(0 3px 2px #30233a30); }}
      .wheel-result {{ opacity:0; transform:translateY(8px); animation:reveal .35s ease 5s forwards; }}
      .wheel-result .label {{ color:#8c7893;font:16px sans-serif;text-align:center;margin-top:8px; }}
      .wheel-result .winner {{ color:#473356;font:800 clamp(28px,7vw,42px) sans-serif;text-align:center; }}
    </style>
    <div class="wheel-wrap"><div class="pointer"></div>{svg}</div>
    <div class="wheel-result"><div class="label">두구두구… 오늘의 선택은</div>
    <div class="winner">{html.escape(items[winner_index])}</div></div>
    """


def clear_wheel():
    st.session_state["wheel_items"] = ""
    st.session_state["wheel_winner"] = None
    st.session_state["wheel_snapshot"] = None
    st.session_state["wheel_round"] = 0


def spin_wheel():
    items = parse_items(st.session_state.get("wheel_items", ""))
    if len(items) >= 2:
        st.session_state["wheel_winner"] = random.randrange(len(items))
        st.session_state["wheel_snapshot"] = tuple(items)
        st.session_state["wheel_round"] = st.session_state.get("wheel_round", 0) + 1


def clear_cards():
    st.session_state["card_items"] = ""
    st.session_state["card_deck"] = None
    st.session_state["card_snapshot"] = None
    st.session_state["card_revealed"] = set()


def shuffle_cards():
    items = parse_items(st.session_state.get("card_items", ""))
    if len(items) >= 2:
        st.session_state["card_deck"] = tuple(random.sample(items, len(items)))
        st.session_state["card_snapshot"] = tuple(items)
        st.session_state["card_revealed"] = set()


def reveal_card(index):
    revealed = set(st.session_state.get("card_revealed", set()))
    revealed.add(index)
    st.session_state["card_revealed"] = revealed


def make_ladder_rungs(count):
    levels = max(10, count * 3)
    rungs = []
    for _ in range(levels):
        candidates = list(range(count - 1))
        random.shuffle(candidates)
        level_rungs = []
        for rung in candidates:
            if random.random() < 0.32 and all(abs(rung - other) > 1 for other in level_rungs):
                level_rungs.append(rung)
        rungs.append(tuple(sorted(level_rungs)))
    if not any(rungs):
        level_index = random.randrange(levels)
        rungs[level_index] = (random.randrange(count - 1),)
    return tuple(rungs)


def map_ladder_results(count, rungs):
    mapped = []
    for start in range(count):
        position = start
        for level in rungs:
            if position in level:
                position += 1
            elif position - 1 in level:
                position -= 1
        mapped.append(position)
    return tuple(mapped)


def create_ladder():
    participants = parse_items(st.session_state.get("ladder_participants", ""))
    prizes = parse_items(st.session_state.get("ladder_prizes", ""))
    if len(participants) >= 2 and len(participants) == len(prizes):
        rungs = make_ladder_rungs(len(participants))
        st.session_state["ladder_rungs"] = rungs
        st.session_state["ladder_results"] = map_ladder_results(len(participants), rungs)
        st.session_state["ladder_snapshot"] = (tuple(participants), tuple(prizes))
        st.session_state["ladder_revealed"] = {}
        st.session_state["ladder_selected"] = 0
        st.session_state["ladder_trace_round"] = 0


def reveal_ladder_result(index):
    results = st.session_state["ladder_results"]
    revealed = dict(st.session_state.get("ladder_revealed", {}))
    revealed[index] = results[index]
    st.session_state["ladder_revealed"] = revealed
    st.session_state["ladder_selected"] = index
    st.session_state["ladder_trace_round"] = st.session_state.get("ladder_trace_round", 0) + 1


def clear_ladder():
    st.session_state["ladder_participants"] = ""
    st.session_state["ladder_prizes"] = ""
    st.session_state["ladder_rungs"] = None
    st.session_state["ladder_results"] = None
    st.session_state["ladder_snapshot"] = None
    st.session_state["ladder_selected"] = 0
    st.session_state["ladder_revealed"] = {}
    st.session_state["ladder_trace_round"] = 0


def ladder_svg(participants, prizes, rungs, selected_index, trace_round):
    width, height = 820, 590
    left, right = 54, 766
    top, bottom = 78, 505
    count = len(participants)
    xs = [left + (right - left) * index / (count - 1) for index in range(count)]
    level_gap = (bottom - top) / (len(rungs) + 1)

    elements = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" data-trace-round="{trace_round}" '
        f'role="img" aria-label="사다리 타기 결과" '
        f'style="display:block;width:100%;height:auto;background:#fff;border-radius:20px">'
    ]
    for index, x in enumerate(xs):
        elements.append(f'<line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{bottom}" stroke="#ddcfe8" stroke-width="3"/>')
        elements.append(
            f'<text x="{x:.1f}" y="42" text-anchor="middle" font-size="15" font-weight="700" fill="#493b56">'
            f'{html.escape(participants[index])}</text>'
        )
        elements.append(
            f'<text x="{x:.1f}" y="548" text-anchor="middle" font-size="14" font-weight="700" fill="#493b56">'
            f'{html.escape(prizes[index])}</text>'
        )

    for level_index, level in enumerate(rungs):
        y = top + (level_index + 1) * level_gap
        for rung in level:
            elements.append(
                f'<line x1="{xs[rung]:.1f}" y1="{y:.1f}" x2="{xs[rung + 1]:.1f}" y2="{y:.1f}" '
                f'stroke="#ddcfe8" stroke-width="3"/>'
            )

    position = selected_index
    commands = [f"M {xs[position]:.1f} {top}"]
    path_length = 0
    current_y = top
    for level_index, level in enumerate(rungs):
        y = top + (level_index + 1) * level_gap
        commands.append(f"L {xs[position]:.1f} {y:.1f}")
        path_length += y - current_y
        current_y = y
        if position in level:
            previous_position = position
            position += 1
            commands.append(f"L {xs[position]:.1f} {y:.1f}")
        elif position - 1 in level:
            previous_position = position
            position -= 1
            commands.append(f"L {xs[position]:.1f} {y:.1f}")
        else:
            previous_position = position
        path_length += abs(xs[position] - xs[previous_position])
    commands.append(f"L {xs[position]:.1f} {bottom}")
    path_length += bottom - current_y
    elements.append(
        f'<path d="{" ".join(commands)}" fill="none" stroke="#ff709c" stroke-width="6" '
        f'stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{path_length:.1f}" '
        f'stroke-dashoffset="{path_length:.1f}">'
        f'<animate attributeName="stroke-dashoffset" from="{path_length:.1f}" to="0" '
        f'dur="1.8s" calcMode="spline" keyTimes="0;1" keySplines="0.15 0.65 0.1 1" fill="freeze"/>'
        f'</path>'
    )
    elements.append(f'<circle cx="{xs[selected_index]:.1f}" cy="{top}" r="8" fill="#ff709c"/>')
    elements.append(f'<circle cx="{xs[position]:.1f}" cy="{bottom}" r="8" fill="#ff709c"/>')
    elements.append("</svg>")
    return "".join(elements)


for key, default in {
    "mode": MODES[0],
    "wheel_items": "",
    "wheel_winner": None,
    "wheel_snapshot": None,
    "wheel_round": 0,
    "card_items": "",
    "card_deck": None,
    "card_snapshot": None,
    "card_revealed": set(),
    "ladder_participants": "",
    "ladder_prizes": "",
    "ladder_rungs": None,
    "ladder_results": None,
    "ladder_snapshot": None,
    "ladder_selected": 0,
    "ladder_revealed": {},
    "ladder_trace_round": 0,
}.items():
    st.session_state.setdefault(key, default)

mode = st.radio("놀이를 골라주세요", MODES, horizontal=True, key="mode", label_visibility="collapsed")
st.markdown("<div style='height:.6rem'></div>", unsafe_allow_html=True)

if mode == MODES[0]:
    st.subheader("🎡 알록달록 룰렛")
    st.markdown('<p class="helper">고민되는 선택지를 한 줄에 하나씩 적어주세요. 항목마다 당첨 확률은 같아요.</p>', unsafe_allow_html=True)
    items = parse_items(st.text_area("룰렛 항목", key="wheel_items", height=150, placeholder="예: 피자\n치킨\n떡볶이", label_visibility="collapsed"))
    if st.session_state.wheel_snapshot is not None and tuple(items) != st.session_state.wheel_snapshot:
        st.session_state.wheel_winner = None
        st.session_state.wheel_snapshot = None
    if len(items) < 2:
        st.info("룰렛을 돌리려면 항목을 2개 이상 입력해주세요.")
        st.button("룰렛 돌리기", disabled=True, use_container_width=True)
    else:
        left, right = st.columns(2)
        with left:
            st.button("🎡 룰렛 돌리기", on_click=spin_wheel, use_container_width=True)
        with right:
            st.button("초기화", on_click=clear_wheel, use_container_width=True)
        if st.session_state.wheel_winner is not None and st.session_state.wheel_snapshot == tuple(items):
            st.components.v1.html(
                make_wheel_svg(items, st.session_state.wheel_winner, st.session_state.wheel_round),
                height=535,
                scrolling=False,
            )
            st.button("다시 돌리기", on_click=spin_wheel, use_container_width=True)
        else:
            st.markdown("**룰렛 항목 미리보기**")
            st.write("　 · 　".join(items))

elif mode == MODES[1]:
    st.subheader("🃏 두근두근 제비뽑기")
    st.markdown('<p class="helper">참가자 이름이나 결과를 한 줄에 하나씩 적어주세요. 카드마다 하나의 결과가 들어가요.</p>', unsafe_allow_html=True)
    items = parse_items(st.text_area("제비뽑기 항목", key="card_items", height=150, placeholder="예: 민지\n서준\n하은", label_visibility="collapsed"))
    if st.session_state.card_snapshot is not None and tuple(items) != st.session_state.card_snapshot:
        st.session_state.card_deck = None
        st.session_state.card_snapshot = None
        st.session_state.card_revealed = set()
    if len(items) < 2:
        st.info("카드를 만들려면 항목을 2개 이상 입력해주세요.")
        st.button("카드 섞기", disabled=True, use_container_width=True)
    else:
        left, right = st.columns(2)
        with left:
            st.button("🔀 카드 섞기", on_click=shuffle_cards, use_container_width=True)
        with right:
            st.button("초기화", on_click=clear_cards, use_container_width=True)
        if st.session_state.card_deck is not None and st.session_state.card_snapshot == tuple(items):
            st.caption("카드를 눌러 하나씩 열어보세요!")
            revealed = st.session_state.card_revealed
            for start in range(0, len(items), 4):
                row = st.columns(min(4, len(items) - start))
                for offset, column in enumerate(row):
                    index = start + offset
                    with column:
                        if index in revealed:
                            with st.container(border=True):
                                st.caption(f"카드 {index + 1}")
                                st.markdown(f"### {st.session_state.card_deck[index]}")
                        else:
                            st.button(
                                f"🃏 카드 {index + 1}",
                                key=f"card_{index}",
                                on_click=reveal_card,
                                args=(index,),
                                use_container_width=True,
                            )
            st.button("다시 섞기", on_click=shuffle_cards, use_container_width=True)

else:
    st.subheader("🪜 함께 타는 사다리")
    st.markdown('<p class="helper">참가자와 결과를 각각 한 줄에 하나씩 입력해주세요. 두 목록의 개수가 같아야 해요.</p>', unsafe_allow_html=True)
    col_a, col_b = st.columns(2)
    with col_a:
        participants = parse_items(st.text_area("참가자 이름", key="ladder_participants", height=155, placeholder="예: 민지\n서준\n하은"))
    with col_b:
        prizes = parse_items(st.text_area("결과 항목", key="ladder_prizes", height=155, placeholder="예: 간식 당첨\n커피 쏘기\n꽝"))

    snapshot = (tuple(participants), tuple(prizes))
    if st.session_state.ladder_snapshot is not None and snapshot != st.session_state.ladder_snapshot:
        st.session_state.ladder_rungs = None
        st.session_state.ladder_results = None
        st.session_state.ladder_snapshot = None
        st.session_state.ladder_revealed = {}
        st.session_state.ladder_selected = 0
        st.session_state.ladder_trace_round = 0

    if len(participants) < 2 or len(prizes) < 2:
        st.info("사다리 타기를 하려면 참가자와 결과를 각각 2개 이상 입력해주세요.")
    elif len(participants) != len(prizes):
        st.warning(f"참가자는 {len(participants)}명, 결과는 {len(prizes)}개예요. 개수를 같게 맞춰주세요.")
    else:
        if not isinstance(st.session_state.ladder_selected, int) or st.session_state.ladder_selected >= len(participants):
            st.session_state.ladder_selected = 0

        left, right = st.columns(2)
        with left:
            st.button("🪜 사다리 만들기", on_click=create_ladder, use_container_width=True)
        with right:
            st.button("초기화", on_click=clear_ladder, use_container_width=True)

        if st.session_state.ladder_snapshot == snapshot and st.session_state.ladder_rungs is not None:
            results = st.session_state.ladder_results
            revealed = st.session_state.ladder_revealed
            st.markdown("**참가자 이름을 눌러 사다리를 타보세요!**")
            for start in range(0, len(participants), 4):
                row = st.columns(min(4, len(participants) - start))
                for offset, column in enumerate(row):
                    index = start + offset
                    label = f"✅ {participants[index]}" if index in revealed else f"👤 {participants[index]}"
                    with column:
                        st.button(
                            label,
                            key=f"ladder_participant_{index}",
                            on_click=reveal_ladder_result,
                            args=(index,),
                            use_container_width=True,
                        )
            st.image(
                ladder_svg(
                    participants,
                    prizes,
                    st.session_state.ladder_rungs,
                    st.session_state.ladder_selected,
                    st.session_state.ladder_trace_round,
                )
            )
            if revealed:
                st.markdown("#### 공개된 결과")
                for index, result_index in sorted(revealed.items()):
                    st.success(f"{participants[index]}님의 결과는 **{prizes[result_index]}**!")
            st.button("다시 만들기", on_click=create_ladder, use_container_width=True)
