import random
import streamlit as st


words = {
    4: ['four', 'word', 'fire', 'road', 'wash', 'love', 'team', 'code', 'wire', 'rain'],
    5: ['bread', 'fifth', 'again', 'apple', 'chore', 'fixed', 'kudos', 'space', 'chose', 'power'],
    6: ['intern', 'praise', 'python', 'friend', 'charge', 'bought', 'silent', 'xiaomi', 'hotdog', 'online']
}


st.set_page_config(page_title='wordle', page_icon=("wordle_logo.png"), layout='centered')


st.markdown("""
<style>
            @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@700;800&display=swap');                        

            html, body, [class*="css"] {
                font-family: 'Space Mono', monospace;
                background-color: #0f0f0f;
                color: #f0f0f0;
            }

            h1 {
                font-family: 'Syne', sans-serif;
                font-weight: 800;
                font-size: 2.8rem;
                letter-spacing: 0.15em;
                text-align: center;
                color: #ffffff;
                margin-bottom: 0;
            }

            .subtitle {
                text-align: center;
                color: grey;
                font-size: 0.75em;
                letter-spacing: 0.2em;
                text-transform: uppercase;
                margin-bottom: 2rem;
            }

            .tile-row {
                display: flex;
                justify-content: center;
                gap: 6px;
                margin-bottom: 6px;
            }

            .tile {
                width: 52px;
                height: 52px;
                display: flex;
                align-items: center;
                justify-content: center;
                font-family: 'Syne', sans-serif;
                font-weight: 800;
                font-size: 1.3rem;
                letter-spacing: 0.05em;
                border-radius: 4px;
                border: 2px solid #333;
                color: #fff;
                text-transform: uppercase;
            }

            .tile.correct {
                background: green;
                border-color: green;
            }
            .tile.present {
                background: gold;
                border-color: gold;
            }
            .tile.absent {
                background: grey;
                border-color: grey;
            }
            .tile.empty {
                background: transparent;
                border-color: grey;
            }

            .banner-win  { 
                background: #1a3a1a; 
                border: 1px solid #538d4e; 
                border-radius: 8px;
                padding: 12px 20px; 
                text-align: center; 
                color: #6abf69;
                font-family: 'Syne', sans-serif; 
                font-size: 1.1rem; 
                margin: 1rem 0; 
            }
            .banner-lose { 
                background: #3a1a1a;    
                border: 1px solid #7a3030; 
                border-radius: 8px;
                padding: 12px 20px; 
                text-align: center; 
                color: #e07070;
                font-family: 'Syne', sans-serif; 
                font-size: 1.1rem; 
                margin: 1rem 0; 
            }
            .banner-warn { 
                background: #2a2a1a; 
                border: 1px solid #7a6a20; 
                border-radius: 8px;
                padding: 10px 20px; 
                text-align: center;     
                color: #c8b840;
                font-size: 0.85rem; 
                margin: 0.5rem 0; 
            }

            .guess-pill {
                display: inline-block;
                background: #1e1e1e;
                border: 1px solid #333;
                border-radius: 20px;
                padding: 4px 14px;
                font-size: 0.75rem;
                color: #aaa;
                letter-spacing: 0.1em;
            }

            div.stButton > button {
                font-family: 'Space Mono', monospace;
                font-weight: 700;
                letter-spacing: 0.1em;
                text-transform: uppercase;
                border-radius: 4px;
                border: 2px solid #538d4e;
                background: transparent;
                color: #538d4e;
                padding: 0.5rem 1.5rem;
                transition: all 0.15s ease;
            }
            div.stButton > button:hover {
            background: #538d4e;
            color: #fff;
            }

            div.stTextInput > div > div > input {
                font-family: 'Space Mono', monospace;
                background: #white;
                border: 2px solid #333;
                border-radius: 4px;
                color: dark-grey;
                font-size: 1rem;
                letter-spacing: 0.15em;
                text-transform: uppercase;
                text-align: center;
            }
            div.stTextInput > div > div > input:focus {
                border-color: #538d4e;
                box-shadow: 0 0 0 2px rgba(83,141,78,0.2);
            }

            .legend {
                display: flex;
                justify-content: center;
                gap: 20px;
                flex-wrap: wrap;
                margin: 1rem 0;
                font-size: 0.72rem;
                color: #777;
                letter-spacing: 0.08em;
            }
            .legend-item { display: flex; align-items: center; gap: 6px; }
            .legend-dot {
                width: 12px; height: 12px; border-radius: 2px; display: inline-block;
            }
</style>
""", unsafe_allow_html=True)


#state helpers
def init_game(length):
    st.session_state.word = random.choice(words[length])
    st.session_state.length = length
    st.session_state.max_guesses = length+1
    st.session_state.guesses = []
    st.session_state.game_over = False
    st.session_state.won = False
    st.session_state.error = ""
    st.session_state.started = True


def evaluate(guess, word):
    result = []
    for i, ch in enumerate(guess):
        if ch == word[i]:
            result.append((ch, "correct"))
        elif ch in word:
            result.append((ch, "present"))
        else:
            result.append((ch, "absent"))
    return result


def render_tile_row(evaluated):
    tiles = "".join(
        f'<div class="tile {status}">{ch.upper()}</div>'
        for ch, status in evaluated
    )
    st.markdown(f'<div class="tile-row">{tiles}</div>', unsafe_allow_html=True)


def render_empty_row(length):
    tiles = "".join(f'<div class="tile empty"></div>' for _ in range(length))
    st.markdown(f'<div class="tile-row">{tiles}</div>', unsafe_allow_html=True)


st.title(":yellow[wor]:green[DLE]!")
st.markdown('<p class="subtitle">guess the hidden word</p>', unsafe_allow_html=True)

#setup screen
if "started" not in st.session_state:
    st.markdown("### Choose word length")
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("4 letters"):
            init_game(4)
            st.rerun()
    with col2:
        if st.button("5 letters"):
            init_game(5)
            st.rerun()
    with col3:
        if st.button("6 letters"):
            init_game(6)
            st.rerun()
    st.stop()


#game screen
word = st.session_state.word
length =  st.session_state.length
max_guesses = st.session_state.max_guesses
guesses = st.session_state.guesses
game_over = st.session_state.game_over
won = st.session_state.won

remaining = max_guesses - len(guesses)
st.markdown(
    f'<div style="text-align:center;margin-bottom:1rem;">'
    f'<span class="guess-pill">guesses left: {remaining}</span></div>',
    unsafe_allow_html=True
)


#tile grid
for g in guesses:
    render_tile_row(evaluate(g, word))

if not game_over:
    empty_rows = max_guesses - len(guesses)
    for _ in range(empty_rows):
        render_empty_row(length)

if st.session_state.get("error"):
    st.markdown(f'<div class="banner-warn">{st.session_state.error}</div>', unsafe_allow_html=True)

if game_over:
    if won:
        st.markdown(f'<div class="banner-win"> Magnifique! You got it in {len(guesses)}!</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="banner-lose"> Tough! Out of guesses - the word was <strong>{word.upper()}</strong></div>', unsafe_allow_html=True)


st.markdown("""
<div class="legend">
    <span class="legend-item"><span class="legend-dot" style="background:green"></span> right position </span>
    <span class="legend-item"><span class="legend-dot" style="background:yellow"></span> wrong position </span>
    <span class="legend-item"><span class="legend-dot" style="background:grey"></span> not in word </span>     
</div>
""", unsafe_allow_html=True)


st.divider()

# input area
if not game_over:
    with st.form("guess_form", clear_on_submit=True):
        guess_input = st.text_input(
            f"Enter your {length}-letter guess",
            max_chars=length,
            label_visibility="collapsed",
            placeholder=f"{'_'*length}"
        )
        submitted = st.form_submit_button("Submit Guess", use_container_width=True)

    if submitted:
        g = guess_input.strip().lower()
        st.session_state.error = ""

        if len(g) != length:
            st.session_state.error = f"Needs exactly {length} letters."
        elif not g.isalpha():
            st.session_state.error = "Letters only, no spaces or symbols."
        else:
            st.session_state.guesses.append(g)
            if g == word:
                st.session_state.game_over = True
                st.session_state.won = True
            elif len(st.session_state.guesses) >= max_guesses:
                st.session_state.game_over = True
        
        st.rerun()


#new game / change length buttons
col_a, col_b = st.columns(2)
with col_a:
    if st.button("New Game (same length)", use_container_width=True):
        init_game(length)
        st.rerun()
with col_b:
    if st.button("Change Length", use_container_width=True):
        del st.session_state.started
        st.rerun()