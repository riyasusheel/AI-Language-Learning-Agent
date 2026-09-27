import streamlit as st
from ai_agent import generate_vocabulary, correct_grammar, conversation_reply, generate_quiz
from database import save_vocabulary, get_vocabulary, save_progress, get_progress


st.set_page_config(
    page_title="AI Language Learning Agent",
    page_icon="🌍",
    layout="wide"
)

st.markdown("""
<style>

.main {
    background-color: #f7f9fc;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1 {
    font-size: 42px !important;
}

h2 {
    font-size: 30px !important;
}

h3 {
    font-size: 22px !important;
}

.stButton > button {
    border-radius: 10px;
    padding: 0.6rem 1.2rem;
    font-weight: 600;
}

.stTextInput input,
.stTextArea textarea {
    border-radius: 10px;
}

.stSelectbox > div {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# Title
st.title("📚 AI Language Learning Agent")
st.write("Your personal AI-powered English language learning assistant.")

st.divider()

# Sidebar

with st.sidebar:

    st.markdown("""
    <style>

    /* Sidebar background */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #111827 0%, #1e293b 100%);
    }

    [data-testid="stSidebar"] * {
        color: white;
    }

    /* App logo */
    .logo-box {
        text-align: center;
        padding: 10px 0 25px 0;
    }

    .logo-icon {
        font-size: 48px;
        margin-bottom: 5px;
    }

    .logo-title {
        font-size: 25px;
        font-weight: 700;
        margin: 0;
    }

    .logo-subtitle {
        font-size: 13px;
        color: #cbd5e1 !important;
        margin-top: 5px;
    }

    /* Navigation heading */
    .nav-title {
        font-size: 12px;
        font-weight: 600;
        color: #94a3b8 !important;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin: 10px 0 10px 5px;
    }

    /* Radio buttons */
    [data-testid="stSidebar"] .stRadio > div {
        gap: 8px;
    }

    [data-testid="stSidebar"] .stRadio label {
        background: transparent;
        border-radius: 12px;
        padding: 9px 12px;
        transition: 0.2s;
    }

    [data-testid="stSidebar"] .stRadio label:hover {
        background-color: rgba(255,255,255,0.10);
    }

    /* Hide radio circles */
    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label > div:first-child {
        display: none;
    }

    /* Bottom card */
    .sidebar-card {
        background: rgba(255,255,255,0.08);
        border: 1px solid rgba(255,255,255,0.10);
        border-radius: 14px;
        padding: 15px;
        margin-top: 25px;
        text-align: center;
    }

    .sidebar-card-title {
        font-weight: 600;
        font-size: 14px;
    }

    .sidebar-card-text {
        font-size: 12px;
        color: #cbd5e1 !important;
        margin-top: 5px;
    }

    </style>
    """, unsafe_allow_html=True)


    # Logo
    st.markdown("""
    <div class="logo-box">
        <div class="logo-icon">📚</div>
        <div class="logo-title">LinguaAI</div>
        <div class="logo-subtitle">Your Personal AI English Tutor</div>
    </div>
    """, unsafe_allow_html=True)


    # Navigation
    st.markdown(
        '<div class="nav-title">Learning</div>',
        unsafe_allow_html=True
    )

    option = st.radio(
        "Navigation",
        [
            "🏠  Home",
            "📚  Vocabulary",
            "✏️  Grammar Correction",
            "💬  Conversation",
            "🧠  Quiz",
            "📊  Progress"
        ],
        label_visibility="collapsed"
    )


    # Bottom information card
    st.markdown("""
    <div class="sidebar-card">
        <div class="sidebar-card-title">
            🤖 AI-Powered Learning
        </div>
        <div class="sidebar-card-text">
            Learn vocabulary, practise conversations,
            improve grammar and test your skills.
        </div>
    </div>
    """, unsafe_allow_html=True)

# Home
# Home
# Home
if option == "🏠  Home":

    st.markdown("""
    <style>
    .hero {
        background: linear-gradient(135deg, #4f46e5, #7c3aed);
        padding: 40px;
        border-radius: 24px;
        color: white;
        margin-bottom: 30px;
    }

    .hero-small {
        font-size: 15px;
        font-weight: 600;
        letter-spacing: 1px;
    }

    .hero-title {
        font-size: 42px;
        font-weight: 800;
        margin-top: 15px;
    }

    .hero-subtitle {
        font-size: 25px;
        font-weight: 600;
        margin-top: 5px;
    }

    .hero-text {
        font-size: 17px;
        margin-top: 20px;
    }
    .feature-card {
    background: white;
    padding: 25px;
    border-radius: 18px;
    border: 1px solid #e5e7eb;
    min-height: 170px;
    }

    .feature-icon {
    font-size: 35px;
    }
  
    .feature-title {
    font-size: 20px;
    font-weight: 700;
    margin-top: 10px;
    }

    .feature-text {
    color: #6b7280;
    margin-top: 8px;
    font-size: 14px;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="hero">
        <div class="hero-small">🤖 AI LANGUAGE LEARNING</div>
        <div class="hero-title">Improve your English.</div>
        <div class="hero-subtitle">One conversation at a time.</div>
        <div class="hero-text">
            Learn vocabulary, practise conversations,
            improve grammar and test your English
            with your personal AI tutor.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## ✨ What would you like to practise?")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📚</div>
            <div class="feature-title">Vocabulary</div>
            <div class="feature-text">
                Discover useful English words and build your vocabulary.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">💬</div>
            <div class="feature-title">Conversation</div>
            <div class="feature-text">
                Practise real-life conversations with your AI tutor.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🧠</div>
            <div class="feature-title">AI Quiz</div>
            <div class="feature-text">
                Test your vocabulary and improve your English skills.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">✏️</div>
            <div class="feature-title">Grammar</div>
            <div class="feature-text">
                Get instant AI-powered grammar corrections and explanations.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📈</div>
            <div class="feature-title">Track Progress</div>
            <div class="feature-text">
                Keep track of your vocabulary, quizzes and learning progress.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🌱</div>
            <div class="feature-title">Keep Improving</div>
            <div class="feature-text">
                Practise regularly and become more confident in English.
            </div>
        </div>
        """, unsafe_allow_html=True)

    

                
elif option == "📚  Vocabulary":
    st.header("📚 Daily Vocabulary")
    st.write("Learn new English words generated by your AI tutor.")

    if st.button("✨ Generate New Word"):
        with st.spinner("🤖 AI is finding a useful word for you..."):
            result = generate_vocabulary()

        if result.startswith("⚠️"):
            st.error(result)

        else:
            st.session_state["vocabulary_word"] = result

            # Extract word, meaning and example
            lines = result.split("\n")

            word = ""
            meaning = ""
            example = ""

            for line in lines:
                if line.startswith("Word:"):
                    word = line.replace("Word:", "").strip()

                elif line.startswith("Meaning:"):
                    meaning = line.replace("Meaning:", "").strip()

                elif line.startswith("Example:"):
                    example = line.replace("Example:", "").strip()

            # Save to database
            if word and meaning and example:
                save_vocabulary(word, meaning, example)

            st.success("✅ Word saved to your learning database!")

    if "vocabulary_word" in st.session_state:
        st.markdown("### 📖 Today's Word")
        st.write(st.session_state["vocabulary_word"])

    else:
        st.info("Click **Generate New Word** to start learning!")


       
   




# Conversation
# Conversation
elif option == "💬  Conversation":
    st.header("💬 AI Conversation Practice")

    st.write("Practice English through real-life conversations with your AI tutor.")

    situation = st.selectbox(
        "Choose a situation:",
        [
            "Meeting someone for the first time",
            "Talking to a professor",
            "Job interview",
            "Ordering food at a restaurant",
            "Making a new friend"
        ]
    )

    message = st.text_input(
        "Your response:",
        placeholder="Type what you would say..."
    )

    if st.button("💬 Send"):

        if message.strip() == "":
            st.warning("Please enter a response first.")

        else:
            with st.spinner("🤖 AI is thinking..."):
                reply = conversation_reply(message, situation)

            if reply.startswith("⚠️"):
                st.error(reply)

            else:
                st.markdown("### 🤖 AI Tutor")
                st.write(reply)
    

# Grammar
# Grammar Correction
elif option == "✏️  Grammar Correction":
    st.header("✏️ AI Grammar Correction")

    st.write("Enter an English sentence and let your AI tutor check it.")

    sentence = st.text_area(
        "Enter your sentence:",
        placeholder="Example: She go to college every day."
    )

    if st.button("🤖 Check Grammar"):

        if sentence.strip() == "":
            st.warning("Please enter a sentence first.")

        else:
            with st.spinner("🤖 AI is checking your grammar..."):
                result = correct_grammar(sentence)

            if result.startswith("⚠️"):
                st.error(result)

            else:
                st.markdown("### 📝 Correction")
                st.write(result)

# Quiz
elif option == "🧠  Quiz":
    st.header("🧠 AI Vocabulary Quiz")

    st.write("Test your English vocabulary with an AI-generated question.")

    if st.button("✨ Generate Quiz Question"):

        with st.spinner("🤖 AI is creating your question..."):
            quiz = generate_quiz()

        if quiz.startswith("⚠️"):
            st.error(quiz)

        else:
            st.session_state["quiz_question"] = quiz
            st.session_state["quiz_submitted"] = False

    if "quiz_question" in st.session_state:

        quiz = st.session_state["quiz_question"]

        lines = quiz.split("\n")

        question = ""
        options = {}
        answer = ""
        explanation = ""

        for line in lines:

            if line.startswith("Question:"):
                question = line.replace("Question:", "").strip()

            elif line.startswith("A:"):
                options["A"] = line.replace("A:", "").strip()

            elif line.startswith("B:"):
                options["B"] = line.replace("B:", "").strip()

            elif line.startswith("C:"):
                options["C"] = line.replace("C:", "").strip()

            elif line.startswith("D:"):
                options["D"] = line.replace("D:", "").strip()

            elif line.startswith("Answer:"):
                answer = line.replace("Answer:", "").strip().upper()

            elif line.startswith("Explanation:"):
                explanation = line.replace("Explanation:", "").strip()

        st.markdown("### 📝 Question")
        st.write(question)

        selected = st.radio(
            "Choose your answer:",
            ["A", "B", "C", "D"],
            format_func=lambda x: f"{x}. {options.get(x, '')}"
        )

        if st.button("✅ Submit Answer"):
            if "quiz_submitted" not in st.session_state:
                st.session_state["quiz_submitted"] = True
                if selected == answer:
                    st.success("🎉 Correct!")
                    score = 1

                else:
                    st.error(f"❌ Incorrect. The correct answer is {answer}.")
                    score = 0

                st.write(f"**Explanation:** {explanation}")

                st.session_state["quiz_score"] = score

                save_progress("Vocabulary Quiz", score)

                st.info(f"Your score: {score}/1")

            else:
                st.info("You have already submitted this question.")

                

    


# Progress
elif option == "📊  Progress":
    st.header("📊 Learning Progress")

    words = get_vocabulary()
    progress = get_progress()

    # Calculate statistics
    words_learned = len(words)
    quizzes_attempted = len(progress)
    correct_answers = sum(item[2] for item in progress)

    if quizzes_attempted > 0:
        accuracy = (correct_answers / quizzes_attempted) * 100
    else:
        accuracy = 0

    # Statistics
    st.subheader("📈 Your Statistics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("📚 Words Learned", words_learned)

    with col2:
        st.metric("🧠 Quizzes", quizzes_attempted)

    with col3:
        st.metric("🎯 Correct Answers", correct_answers)

    with col4:
        st.metric("📊 Accuracy", f"{accuracy:.0f}%")

    st.divider()

    # Vocabulary History
    st.subheader("📚 Vocabulary Learned")

    if words:

        for word in words:
            st.markdown(f"### {word[1]}")
            st.write(f"**Meaning:** {word[2]}")
            st.write(f"**Example:** {word[3]}")
            st.divider()

    else:
        st.info("No vocabulary words saved yet.")

    # Quiz History
    st.subheader("🧠 Quiz Performance")

    if progress:

        st.write(f"Quizzes attempted: **{quizzes_attempted}**")
        st.write(f"Correct answers: **{correct_answers}**")
        st.write(f"Accuracy: **{accuracy:.0f}%**")

    else:
        st.info("No quiz attempts yet.")