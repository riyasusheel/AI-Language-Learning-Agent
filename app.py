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

    pages = [
    "🏠  Home",
    "📚  Vocabulary",
    "✏️  Grammar Correction",
    "💬  Conversation",
    "🧠  Quiz",
    "📊  Progress"
    ]
    if "selected_page" not in st.session_state:
        st.session_state["selected_page"] = "🏠  Home"
    st.markdown('<div class="nav-title">MENU</div>', unsafe_allow_html=True)
    option = st.radio(
        "Navigation",
        pages,
        index=pages.index(st.session_state["selected_page"]),
        label_visibility="collapsed"
    )
    st.session_state["selected_page"] = option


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
    padding: 26px;
    border-radius: 20px;
    border: 1px solid #e5e7eb;
    min-height: 190px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.05);
    transition: all 0.25s ease;
    position: relative;
    overflow: hidden;
    }

    .feature-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 25px rgba(0,0,0,0.10);
    border-color: #c7d2fe;
    }

    .feature-icon-box {
    width: 58px;
    height: 58px;
    border-radius: 16px;
    background: #eef2ff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 30px;
    }

    .feature-title {
    font-size: 21px;
    font-weight: 700;
    margin-top: 18px;
    color: #111827;
    }

    .feature-text {
    color: #6b7280;
    margin-top: 8px;
    font-size: 14px;
    line-height: 1.6;
    }

    .feature-link {
    margin-top: 18px;
    font-size: 13px;
    font-weight: 600;
    color: #4f46e5;
    }

    .feature-button {
    margin-top: 15px;
    }

    .feature-button button {
    width: 100%;
    border-radius: 10px;
    border: 1px solid #e0e7ff;
    background: #f5f3ff;
    color: #4f46e5;
    font-weight: 600;
    transition: all 0.2s ease;
    }

    .feature-button button:hover {
    background: #4f46e5;
    color: white;
    border-color: #4f46e5;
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
            <div class="feature-icon-box">📚</div>
            <div class="feature-title">Vocabulary</div>
            <div class="feature-text">
                Discover useful English words, learn their meanings,
                and build a stronger vocabulary every day.
            </div>
            <div class="feature-link">Explore Vocabulary →</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown('<div class="feature-button">', unsafe_allow_html=True)
        if st.button("Explore Vocabulary →", key="home_vocabulary"):
            st.session_state["selected_page"] = "📚  Vocabulary"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
          
           

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon-box">💬</div>
            <div class="feature-title">Conversation</div>
            <div class="feature-text">
                Practise real-life conversations and become more confident
                speaking English with your AI tutor.
            </div>
            <div class="feature-link">Start Conversation →</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown('<div class="feature-button">', unsafe_allow_html=True)
        if st.button("Start Conversation →", key="home_conversation"):
            st.session_state["selected_page"] = "💬  Conversation"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon-box">🧠</div>
            <div class="feature-title">AI Quiz</div>
            <div class="feature-text">
                Test your vocabulary with personalized AI-generated
                questions and challenge your English skills.
            </div>
            <div class="feature-link">Take a Quiz →</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown('<div class="feature-button">', unsafe_allow_html=True)
        if st.button("Take Quiz →", key="home_quiz"):
            st.session_state["selected_page"] = "🧠  Quiz"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon-box">✏️</div>
            <div class="feature-title">Grammar</div>
            <div class="feature-text">
                Improve your writing with instant grammar corrections
                and clear explanations from your AI tutor.
            </div>
            <div class="feature-link">Check Grammar →</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown('<div class="feature-button">', unsafe_allow_html=True)
        if st.button("Check Grammar →", key="home_grammar"):
            st.session_state["selected_page"] = "✏️  Grammar Correction"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon-box">📈</div>
            <div class="feature-title">Track Progress</div>
            <div class="feature-text">
                See your vocabulary, quiz performance and learning
                progress all in one place.
            </div>
            <div class="feature-link">View Progress →</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown('<div class="feature-button">', unsafe_allow_html=True)
        if st.button("View Progress →", key="home_progress"):
            st.session_state["selected_page"] = "📊  Progress"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon-box">🌱</div>
            <div class="feature-title">Keep Improving</div>
            <div class="feature-text">
                Practise consistently, build confidence and take another
                step toward mastering English every day.
            </div>
            <div class="feature-link">Keep Learning →</div>
        </div>
        """, unsafe_allow_html=True)

    

                
elif option == "📚  Vocabulary":
    st.markdown("""
    <style>
    .page-header {
        background: linear-gradient(135deg, #4f46e5, #7c3aed);
        padding: 30px;
        border-radius: 22px;
        color: white;
        margin-bottom: 25px;
    }
    .page-header h1 {
        font-size: 32px;
        margin: 0;
        color: white;
    }
    .page-header p {
        margin: 8px 0 0 0;
        font-size: 15px;
        opacity: 0.9;
    }
    .word-card {
        background: white;
        padding: 35px;
        border-radius: 22px;
        border: 1px solid #e5e7eb;
        box-shadow: 0 6px 20px rgba(0,0,0,0.06);
        margin-top: 20px;
    }
    .word-label {
        font-size: 13px;
        font-weight: 700;
        color: #6366f1;
        text-transform: uppercase;
        letter-spacing: 1.5px;
    }
    .word-title {
        font-size: 38px;
        font-weight: 800;
        color: #111827;
        margin-top: 8px;
    }
    .word-section {
        margin-top: 22px;
    }
    .word-section-title {
        font-size: 14px;
        font-weight: 700;
        color: #374151;
    }
    .word-section-text {
        color: #6b7280;
        font-size: 16px;
        line-height: 1.6;
        margin-top: 5px;
    }
    .tip-card {
        background: #eef2ff;
        padding: 18px;
        border-radius: 15px;
        margin-top: 20px;
        color: #3730a3;
    }
    </style>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div class="page-header">
        <h1>📚 Daily Vocabulary</h1>
        <p>Expand your English vocabulary one useful word at a time.</p>
    </div>
    """, unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("✨ Generate New Word", use_container_width=True):
            with st.spinner("🤖 Your AI tutor is finding a useful word..."):
                result = generate_vocabulary()
            if result.startswith("⚠️"):
                st.error(result)
            else:
                st.session_state["vocabulary_word"] = result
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
                if word and meaning and example:
                    save_vocabulary(word, meaning, example)
                st.success("✅ New word added to your learning collection!")
    if "vocabulary_word" in st.session_state:
        result = st.session_state["vocabulary_word"]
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
        st.markdown(f"""
        <div class="word-card">
            <div class="word-label">✨ Today's Word</div>
            <div class="word-title">{word}</div>
            <div class="word-section">
                <div class="word-section-title">Meaning</div>
                <div class="word-section-text">{meaning}</div>
            </div>
            <div class="word-section">
                <div class="word-section-title">Example</div>
                <div class="word-section-text">“{example}”</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="tip-card">
            💡 <b>Ready to learn?</b><br>
            Generate a new word and start building your vocabulary.
        </div>
        """, unsafe_allow_html=True)
    

           

               

    


       
   




# Conversation
# Conversation

elif option == "💬  Conversation":
    st.markdown("""
    <style>
    .conversation-header {
        background: linear-gradient(135deg, #4f46e5, #7c3aed);
        padding: 30px;
        border-radius: 22px;
        color: white;
        margin-bottom: 25px;
    }
    .conversation-header h1 {
        font-size: 32px;
        margin: 0;
        color: white;
    }
    .conversation-header p {
        margin: 8px 0 0 0;
        font-size: 15px;
        opacity: 0.9;
    }
    .situation-card {
        background: white;
        padding: 22px;
        border-radius: 20px;
        border: 1px solid #e5e7eb;
        box-shadow: 0 6px 20px rgba(0,0,0,0.06);
        margin-bottom: 25px;
    }
    .situation-label {
        font-size: 13px;
        font-weight: 700;
        color: #6366f1;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-bottom: 8px;
    }
    .chat-card {
        background: white;
        padding: 25px;
        border-radius: 20px;
        border: 1px solid #e5e7eb;
        box-shadow: 0 6px 20px rgba(0,0,0,0.06);
        margin-top: 25px;
    }
    .chat-label {
        font-size: 13px;
        font-weight: 700;
        color: #6366f1;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-bottom: 15px;
    }
    .student-message {
        background: #eef2ff;
        padding: 14px 18px;
        border-radius: 15px;
        margin: 10px 0 15px 25px;
        color: #312e81;
        line-height: 1.6;
    }
    .ai-message {
        background: #f3f4f6;
        padding: 14px 18px;
        border-radius: 15px;
        margin: 10px 25px 10px 0;
        color: #374151;
        line-height: 1.6;
    }
    .conversation-tip {
        background: #eef2ff;
        padding: 18px 20px;
        border-radius: 15px;
        margin-top: 20px;
        color: #3730a3;
        line-height: 1.6;
    }
    </style>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div class="conversation-header">
        <h1>💬 AI Conversation Practice</h1>
        <p>Practise real-life conversations and build confidence in English.</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div class="situation-card">
        <div class="situation-label">🎯 Choose Your Situation</div>
    </div>
    """, unsafe_allow_html=True)
    situation = st.selectbox(
        "Choose a situation:",
        [
            "Meeting someone for the first time",
            "Talking to a professor",
            "Job interview",
            "Ordering food at a restaurant",
            "Making a new friend"
        ],
        label_visibility="collapsed"
    )
    st.markdown("### 🗣️ Your Response")
    message = st.text_area(
        "Your response:",
        placeholder="Type what you would say in this situation...",
        height=120,
        label_visibility="collapsed"
    )
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("💬 Send to AI Tutor", use_container_width=True):
            if message.strip() == "":
                st.warning("Please enter a response first.")
            else:
                with st.spinner("🤖 Your AI tutor is thinking..."):
                    reply = conversation_reply(message, situation)
                if reply.startswith("⚠️"):
                    st.error(reply)
                else:
                    st.markdown("""
                    <div class="chat-card">
                        <div class="chat-label">💬 Conversation</div>
                        <div class="student-message">
                            <b>👤 You</b><br>
                        </div>
                        <div class="ai-message">
                            <b>🤖 AI Tutor</b><br>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    st.write(f"**You:** {message}")
                    st.write(f"**AI Tutor:** {reply}")
    st.markdown("""
    <div class="conversation-tip">
        💡 <b>Tip:</b> Don't worry about making mistakes. Try to respond
        naturally and use the AI feedback to improve your English.
    </div>
    """, unsafe_allow_html=True)

    

# Grammar
# Grammar Correction
elif option == "✏️  Grammar Correction":
    st.markdown("""
    <style>
    .grammar-header {
        background: linear-gradient(135deg, #4f46e5, #7c3aed);
        padding: 30px;
        border-radius: 22px;
        color: white;
        margin-bottom: 25px;
    }
    .grammar-header h1 {
        font-size: 32px;
        margin: 0;
        color: white;
    }
    .grammar-header p {
        margin: 8px 0 0 0;
        font-size: 15px;
        opacity: 0.9;
    }
    .grammar-tip {
        background: #eef2ff;
        padding: 18px 20px;
        border-radius: 15px;
        margin-top: 20px;
        color: #3730a3;
        line-height: 1.6;
    }
    .correction-card {
        background: white;
        padding: 25px;
        border-radius: 20px;
        border: 1px solid #e5e7eb;
        box-shadow: 0 6px 20px rgba(0,0,0,0.06);
        margin-top: 25px;
    }
    .correction-label {
        font-size: 13px;
        font-weight: 700;
        color: #6366f1;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-bottom: 10px;
    }
    </style>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div class="grammar-header">
        <h1>✏️ AI Grammar Correction</h1>
        <p>Write naturally. Get instant feedback. Improve with every sentence.</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("### 📝 Your Sentence")
    sentence = st.text_area(
        "Enter your sentence:",
        placeholder="Example: She go to college every day.",
        height=150,
        label_visibility="collapsed"
    )
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🤖 Check My Grammar", use_container_width=True):
            if sentence.strip() == "":
                st.warning("Please enter a sentence first.")
            else:
                with st.spinner("🤖 Your AI tutor is checking your sentence..."):
                    result = correct_grammar(sentence)
                if result.startswith("⚠️"):
                    st.error(result)
                else:
                    st.markdown("""
                    <div class="correction-card">
                        <div class="correction-label">✨ AI Feedback</div>
                    </div>
                    """, unsafe_allow_html=True)
                    st.write(result)
    st.markdown("""
    <div class="grammar-tip">
        💡 <b>Tip:</b> Try writing complete sentences. The more you practise,
        the better your grammar will become.
    </div>
    """, unsafe_allow_html=True) 




# Quiz
elif option == "🧠  Quiz":
    st.markdown("""
    <style>
    .quiz-header {
        background: linear-gradient(135deg, #4f46e5, #7c3aed);
        padding: 30px;
        border-radius: 22px;
        color: white;
        margin-bottom: 25px;
    }
    
    .quiz-header h1 {
        font-size: 32px;
        margin: 0;
        color:white;
    }
    
    .quiz-header p {
        margin: 8px 0 0 0;
        font-size: 15px;
        opacity: 0.9;
    }
    
    .quiz-card {
        background: white;
        padding: 30px;
        border-radius: 22px;
        border: 1px solid #e5e7eb;
        box-shadow: 0 6px 20px rgba(0,0,0,0.06);
        margin-top: 25px;
    }
    
    .quiz-label {
        font-size: 13px;
        font-weight: 700;
        color: #6366f1;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-bottom: 12px;
    }
    
    .quiz-question {
        font-size: 21px;
        font-weight: 700;
        color: #111827;
        line-height: 1.5;
    }
    
    .quiz-tip {
        background: #eef2ff;
        padding: 18px 20px;
        border-radius: 15px;
        margin-top: 20px;
        color: #3730a3;
        line-height: 1.6;
    }
    </style>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div class="quiz-header">
        <h1>🧠 AI Vocabulary Quiz</h1>
        <p>Test your vocabulary and challenge yourself with AI-generated questions.</p>
    </div>
    """, unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("✨ Generate New Quiz", use_container_width=True):
            with st.spinner("🤖 Your AI tutor is creating a question..."):
                quiz = generate_quiz()
            if quiz.startswith("⚠️"):
                st.error(quiz)
            else:
                st.session_state["quiz_question"] = quiz
                st.session_state["quiz_submitted"] = False
                st.session_state.pop("quiz_score", None)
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
                
        st.markdown(f"""
        <div class="quiz-card">
            <div class="quiz-label">📝 Question</div>
            <div class="quiz-question">{question}</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("### 🎯 Choose Your Answer") 
        selected = st.radio(
            "Choose your answer:",
            ["A", "B", "C", "D"],
            format_func=lambda x: f"{x}. {options.get(x, '')}",
            label_visibility="collapsed"
        )
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("✅ Submit Answer", use_container_width=True):
                if not st.session_state.get("quiz_submitted", False):
                    st.session_state["quiz_submitted"] = True
                    if selected == answer:
                        st.session_state["quiz_score"] = 1
                        st.success("🎉 Correct! Great job!")
                    else:
                        st.session_state["quiz_score"] = 0
                        st.error(f"❌ Incorrect. The correct answer is {answer}.")
                    st.markdown("### 💡 Explanation")
                    st.info(explanation)
                    save_progress("Vocabulary Quiz", st.session_state["quiz_score"])
                else:
                    st.info("You have already submitted this question.")
        if st.session_state.get("quiz_submitted", False):
            score = st.session_state.get("quiz_score", 0)
            st.markdown("### 📊 Your Result")
            if score == 1:
                st.success("🎯 Score: 1/1 — Excellent work!")
            else:
                st.warning("🎯 Score: 0/1 — Keep practising!")
    else:
        st.markdown("""
        <div class="quiz-tip">
            💡 <b>Ready for a challenge?</b><br>
            Generate a quiz question and test your English vocabulary.
        </div>
        """, unsafe_allow_html=True)

       

        

                

    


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