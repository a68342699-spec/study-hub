import random

import streamlit as st

from animation import launch_animation
from calculator import calculate
from questions import FORMULAS, HISTORY, SCIENCE

GAME_URL = "https://nitro.car/"
SECRET_PHRASE = "run the ones"  # never show this on the page

st.set_page_config(page_title="Study Place", page_icon="📚", layout="wide")
state = st.session_state


# ---------- Reward screen ----------
def leave_game():
    state.playing = False


def show_game():
    st.html("""
    <style>
      .stMainBlockContainer { padding: 3.75rem 1rem 0; }
      .stElementContainer:has(iframe[data-testid="stIFrame"]),
      iframe[data-testid="stIFrame"] {
        height: calc(100vh - 9.5rem) !important; min-height: 400px; flex: none !important;
      }
    </style>
    """)
    with st.container(horizontal=True, vertical_alignment="center"):
        st.button("← Back to studying", on_click=leave_game)
        st.markdown(f"🚗 Game by [nitro.car]({GAME_URL})")
    st.iframe(GAME_URL, height=750)
    st.html(launch_animation())


# ---------- Calculator ----------
def run_calculator():
    text = state.calc.strip()
    state.calc_result = None
    if " ".join(text.lower().split()) == SECRET_PHRASE:
        state.playing = True
        state.calc = ""
    elif text:
        try:
            state.calc_result = (True, f"{text} = {calculate(text)}")
        except ValueError as error:
            state.calc_result = (False, str(error))


def press(key):
    if key == "C":
        state.calc, state.calc_result = "", None
    elif key == "⌫":
        state.calc = state.calc[:-1]
    elif key == "=":
        run_calculator()
    else:
        state.calc += key


def show_calculator():
    st.subheader("Calculator")
    st.text_input(
        "Type a problem and press Enter",
        key="calc",
        on_change=run_calculator,
        placeholder="12 * (3 + 4)",
    )
    if state.calc_result:
        worked, message = state.calc_result
        (st.success if worked else st.error)(message.replace("*", r"\*"))

    rows = ["C ( ) ⌫", "7 8 9 ÷", "4 5 6 ×", "1 2 3 -", "0 . = +", "sqrt( ^ π %"]
    for row in rows:
        with st.container(horizontal=True, gap="small"):
            for key in row.split():
                st.button(
                    {"%": "mod", "+": r"\+", "-": r"\-"}.get(key, key),
                    key=f"key|{key}",
                    on_click=press,
                    args=(key,),
                    type="primary" if key == "=" else "secondary",
                    width="stretch",
                )
    st.caption("Also works: sin, cos, tan (in degrees), log, ln, abs, factorial. % gives the remainder.")


# ---------- Quizzes ----------
def reset_quiz(quiz_id, count):
    state.pop(f"done|{quiz_id}", None)
    for i in range(count):
        state[f"answer|{quiz_id}|{i}"] = None


def show_quiz(quiz_id, questions):
    with st.form(f"form|{quiz_id}", border=False):
        finished = state.get(f"done|{quiz_id}", False)
        slots = []
        for i, (question, options) in enumerate(questions):
            shuffled = random.Random(question).sample(options, len(options))
            key = f"answer|{quiz_id}|{i}"
            state.setdefault(key, None)
            choice = st.radio(f"**{i + 1}. {question}**", shuffled, key=key)
            slots.append((st.empty(), choice, options[0]))
        if st.form_submit_button("Check my answers", type="primary"):
            finished = state[f"done|{quiz_id}"] = True

    if finished:
        score = 0
        for slot, choice, correct in slots:
            if choice == correct:
                score += 1
                slot.success("Correct!")
            elif choice is None:
                slot.warning("Not answered yet.")
            else:
                slot.error(f"Not quite. The answer is {correct}.")
        st.subheader(f"Score: {score} / {len(questions)}")
        st.button("Try again", key=f"retry|{quiz_id}", on_click=reset_quiz, args=(quiz_id, len(questions)))


# ---------- Page ----------
state.setdefault("playing", False)
state.setdefault("calc", "")
state.setdefault("calc_result", None)

# Streamlit forgets choices that aren't on screen, so hold on to them.
for key in list(state):
    if key in ("grade", "topic") or str(key).startswith("answer|"):
        state[key] = state[key]

if state.playing:
    show_game()
    st.stop()

st.title("📚 Study Place")
st.write(
    "Free study help in one place: a math calculator with formulas, science practice "
    "questions for grades 1–12, and \"Who is this person?\" history quizzes."
)
math_tab, science_tab, history_tab = st.tabs(["🧮 Math", "🔬 Science", "🏛️ History"])

with math_tab:
    left, right = st.columns([2, 3], gap="large")
    with left:
        show_calculator()
    with right:
        st.subheader("Formulas")
        for n, (topic, formulas) in enumerate(FORMULAS.items()):
            with st.expander(topic, expanded=n == 0):
                for name, formula in formulas:
                    st.markdown(f"**{name}:** ${formula}$")

with science_tab:
    st.subheader("Practice questions")
    state.setdefault("grade", 1)
    grade = st.selectbox("Grade level", list(SCIENCE), key="grade", format_func=lambda g: f"Grade {g}")
    show_quiz(f"science-{grade}", SCIENCE[grade])

with history_tab:
    st.subheader("Who is this person?")
    state.setdefault("topic", next(iter(HISTORY)))
    topic = st.selectbox("Quiz", list(HISTORY), key="topic")
    show_quiz(f"history-{topic}", HISTORY[topic])
