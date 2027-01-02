import hashlib
import random

import streamlit as st

from calculator import calculate
from questions import FORMULAS, HISTORY, SCIENCE

GAME_URL = "https://nitro.car/"
# SHA-256 of each phrase (lowercase, single spaces), so the phrases are not readable here.
FIRST_STEP = "53ae79b10930364fec965386acc392e2f8d1606032dc41abf4b82e6d5946e779"
SECOND_STEP = "8f7cf590accbe6e62c2d1b25c222a3d111e8c2b22e725982542455d210efcee7"

st.set_page_config(page_title="Study Place", page_icon="📚", layout="wide")
state = st.session_state


# ---------- Game screen ----------
def matches(text, step):
    return hashlib.sha256(" ".join(text.lower().split()).encode()).hexdigest() == step


def check_second_step():
    if matches(state.entry, SECOND_STEP):
        state.waiting, state.playing = False, True
    state.entry = ""


def show_blank_page():
    st.html("""
    <style>
      [data-testid="stHeader"], [data-testid="InputInstructions"] { display: none !important; }
      .stMainBlockContainer { max-width: 26rem; padding-top: 40vh; }
    </style>
    """)
    st.text_input("Input", key="entry", on_change=check_second_step, label_visibility="collapsed", autocomplete="off")


def leave_game():
    state.playing = False


# Browsers send key presses only to the frame in use, so the page can't see P while
# the game has the keyboard. Pointing at the page takes the keyboard back from the
# game, and pointing at the game returns it.
FOCUS_SCRIPT = """
<script>
(() => {
  clearInterval(window.gameFocusTimer);
  let game = null, outside = false;
  const takeBack = () => { if (game) game.blur(); window.focus(); };
  const onMove = () => {
    if (game && (!outside || !document.hasFocus())) { outside = true; takeBack(); }
  };
  document.addEventListener("mousemove", onMove);
  window.gameFocusTimer = setInterval(() => {
    if (!game) {  // the game's frame can appear after this script runs
      game = document.querySelector('iframe[data-testid="stIFrame"]');
      if (!game) return;
      game.dataset.focusReady = "1";
      game.addEventListener("mouseenter", () => { outside = false; game.focus(); });
      game.addEventListener("mouseleave", () => { outside = true; takeBack(); });
    } else if (!game.isConnected) {
      clearInterval(window.gameFocusTimer);
      document.removeEventListener("mousemove", onMove);
    } else if (outside && document.activeElement === game) {
      takeBack();  // the game can grab the keyboard again while it loads
    }
  }, 250);
})();
</script>
"""


def show_game():
    st.html("""
    <style>
      .stMainBlockContainer { padding: 3.75rem 0 0; max-width: none; }
      .stMainBlockContainer .stVerticalBlock { gap: 0; }
      .stElementContainer:has(iframe[data-testid="stIFrame"]),
      iframe[data-testid="stIFrame"] {
        height: calc(100vh - 4rem) !important; min-height: 400px; flex: none !important;
      }
      .st-key-exit { position: absolute !important; left: -9999px; }
    </style>
    """)
    st.iframe(GAME_URL, height=750)
    # Off-screen button: it only exists so that P has something to press.
    with st.container(key="exit"):
        st.button("Exit", on_click=leave_game, shortcut="p")
    st.html(FOCUS_SCRIPT, unsafe_allow_javascript=True)


# ---------- Calculator ----------
def run_calculator():
    text = state.calc.strip()
    state.calc_result = None
    if matches(text, FIRST_STEP):
        state.waiting = True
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
    done_key = f"done|{quiz_id}"
    top = st.container()
    with st.form(f"form|{quiz_id}", border=False):
        slots = []
        for i, (question, options) in enumerate(questions):
            shuffled = random.Random(question).sample(options, len(options))
            key = f"answer|{quiz_id}|{i}"
            state.setdefault(key, None)
            with st.container(border=True):
                st.caption(f"Question {i + 1} of {len(questions)}")
                choice = st.radio(f"**{question}**", shuffled, key=key)
                slots.append((st.empty(), choice, options[0]))
        if st.form_submit_button("Check my answers", type="primary"):
            state[done_key] = True

    if not state.get(done_key):
        return
    score = 0
    for slot, choice, correct in slots:
        if choice == correct:
            score += 1
            slot.success("Correct!", icon=":material/check_circle:")
        elif choice is None:
            slot.warning("Not answered yet.", icon=":material/help:")
        else:
            slot.error(f"Not quite. The answer is {correct}.", icon=":material/cancel:")
    state.best[quiz_id] = max(score, state.best.get(quiz_id, 0))

    total = len(questions)
    message = "Perfect score!" if score == total else "Nice work." if score >= total * 0.6 else "Keep practicing."
    for place, spot in ((top, "top"), (st.container(), "bottom")):
        with place.container(border=True):
            st.subheader(f"Score: {score} / {total}", anchor=False)
            st.progress(score / total, text=message)
            st.button(
                "Try again",
                key=f"retry-{spot}|{quiz_id}",
                icon=":material/refresh:",
                on_click=reset_quiz,
                args=(quiz_id, total),
            )


# ---------- Pages ----------
STYLE = """
<style>
  .stMainBlockContainer { max-width: 68rem; padding-top: 5.5rem; }
  .sp-hero { background: #1f4f45; color: #fff; border-radius: 1rem; padding: clamp(1.5rem, 5vw, 3rem);
    background-image: linear-gradient(#ffffff12 1px, transparent 1px), linear-gradient(90deg, #ffffff12 1px, transparent 1px);
    background-size: 28px 28px; }
  .sp-hero h1 { color: #fff; font-size: clamp(2rem, 6vw, 3.2rem); line-height: 1.1; margin: 0 0 .6rem; padding: 0; }
  .sp-hero p { font-size: 1.1rem; max-width: 36rem; margin: 0; color: #e3efe9; }
  .st-key-card-math, .st-key-card-science, .st-key-card-history { border-top: 5px solid #c9822b !important; }
  .st-key-card-science { border-top-color: #1f6f5c !important; }
  .st-key-card-history { border-top-color: #a8433a !important; }
</style>
"""


def quizzes_done(subject):
    return sum(quiz_id.startswith(f"{subject}-") for quiz_id in state.best)


def home_page():
    st.html("""
    <div class="sp-hero">
      <h1>Study Place</h1>
      <p>Free study help in one place: a math calculator with formulas, science practice questions
      for grades 1–12, and "Who is this person?" history quizzes.</p>
    </div>
    """)
    st.subheader("Choose a subject", anchor=False)
    cards = [
        ("math", "Math", "Work out problems and look up formulas for geometry, algebra and more.", None),
        ("science", "Science", "Five practice questions for every grade, from 1 to 12.", len(SCIENCE)),
        ("history", "History", "Read the clue and work out who the person is.", len(HISTORY)),
    ]
    for column, (subject, name, text, count) in zip(st.columns(3), cards):
        with column, st.container(border=True, key=f"card-{subject}", height="stretch"):
            st.markdown(f"#### {name}")
            st.write(text)
            if count:
                done = quizzes_done(subject)
                st.progress(done / count, text=f"{done} of {count} quizzes done")
            st.page_link(PAGES[subject], label=f"Open {name}", icon=":material/arrow_forward:")

    st.subheader("Your progress", anchor=False)
    if state.best:
        points, possible = sum(state.best.values()), 5 * len(state.best)
        quizzes, correct, average = st.columns(3)
        quizzes.metric("Quizzes done", f"{len(state.best)} of {len(SCIENCE) + len(HISTORY)}", border=True)
        correct.metric("Correct answers", f"{points} of {possible}", border=True)
        average.metric("Average score", f"{points / possible:.0%}", border=True)
        st.caption("Uses your best score on each quiz. Progress resets when you close or refresh the page.")
    else:
        st.info("Finish a science or history quiz and your scores will show up here.", icon=":material/insights:")


def math_page():
    st.title("Math", anchor=False)
    st.write("Solve a problem with the calculator, or look up a formula.")
    left, right = st.columns([2, 3], gap="large")
    with left, st.container(border=True):
        show_calculator()
    with right:
        st.subheader("Formulas", anchor=False)
        for n, (topic, formulas) in enumerate(FORMULAS.items()):
            with st.expander(topic, expanded=n == 0):
                for name, formula in formulas:
                    st.markdown(f"**{name}:** ${formula}$")


def science_page():
    st.title("Science", anchor=False)
    st.write("Pick your grade and answer five practice questions.")
    grade = st.selectbox("Grade level", list(SCIENCE), key="grade", format_func=lambda g: f"Grade {g}", width=280)
    show_quiz(f"science-{grade}", SCIENCE[grade])


def history_page():
    st.title("Who is this person?", anchor=False)
    st.write("Each clue describes someone from history. Choose the right name.")
    topic = st.selectbox("Quiz", list(HISTORY), key="topic", width=280)
    show_quiz(f"history-{topic}", HISTORY[topic])


PAGES = {
    "home": st.Page(home_page, title="Home", icon=":material/home:", default=True),
    "math": st.Page(math_page, title="Math", icon=":material/calculate:", url_path="math"),
    "science": st.Page(science_page, title="Science", icon=":material/science:", url_path="science"),
    "history": st.Page(history_page, title="History", icon=":material/account_balance:", url_path="history"),
}

# ---------- Run ----------
for key, value in {"playing": False, "waiting": False, "calc": "", "calc_result": None, "best": {},
                   "grade": 1, "topic": next(iter(HISTORY))}.items():
    state.setdefault(key, value)

# Streamlit forgets choices that aren't on screen, so hold on to them.
for key in list(state):
    if key in ("grade", "topic", "calc") or str(key).startswith("answer|"):
        state[key] = state[key]

page = st.navigation(list(PAGES.values()), position="hidden" if state.playing or state.waiting else "top")
if state.playing:
    show_game()
elif state.waiting:
    show_blank_page()
else:
    st.set_page_config(page_title="Study Place" if page.title == "Home" else f"{page.title} | Study Place")
    st.html(STYLE)
    page.run()
