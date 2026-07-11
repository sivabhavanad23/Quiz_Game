import streamlit as st
import random

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Quiz Time | Bhavana",
    page_icon="📝",
    layout="centered"
)

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Poppins:wght@400;500&display=swap');

.stApp {
    background-color: #f3e8d6;
    background-image: linear-gradient(135deg,#f5ecdf,#e8dcc8);
    color:#2b2013;
    font-family:'Poppins',sans-serif;
}

.title-text {
    text-align:center;
    font-size:42px;
    font-weight:800;
    background:linear-gradient(45deg,#a97142,#c9a06f,#8c6a4f);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}

.author-name {
    font-family:'Playfair Display',serif;
    font-size:18px;
    font-weight:700;
    color:#43310f;
    letter-spacing:3px;
    border-top:1px solid #a97142;
    border-bottom:1px solid #a97142;
    padding:5px 20px;
}

.author-badge {
    text-align:center;
    margin-bottom:25px;
}

p,label,.stMarkdown,.stRadio label,span{
    color:#2b2013 !important;
}


div.stButton > button {

    background:linear-gradient(90deg,#d4b483,#c9a06f);
    color:#3e3226;
    font-weight:700;
    border-radius:12px;
    padding:10px 25px;
    border:none;

}

div.stButton > button:hover {

    transform:scale(1.03);
    box-shadow:0 0 12px #a97142;

}

</style>
""", unsafe_allow_html=True)


# ---------- HEADER ----------
st.markdown(
    '<div class="title-text">📝 Quiz Time</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="author-badge"><span class="author-name">Bhavana</span></div>',
    unsafe_allow_html=True
)


# ---------- QUESTION BANK ----------
question_bank = [

{
"question":"What does CPU stand for?",
"options":[
"Central Process Unit",
"Central Processing Unit",
"Computer Personal Unit",
"Central Processor Utility"
],
"answer":"Central Processing Unit"
},

{
"question":"Which language is primarily used for Data Science?",
"options":["Java","Python","C++","PHP"],
"answer":"Python"
},

{
"question":"Which data structure uses FIFO?",
"options":["Stack","Queue","Tree","Graph"],
"answer":"Queue"
},

{
"question":"What does HTML stand for?",
"options":[
"Hyper Trainer Markup Language",
"HyperText Markup Language",
"Hyper Text Marking Language",
"High Text Markup Language"
],
"answer":"HyperText Markup Language"
},

{
"question":"Which is NOT a Python data type?",
"options":["List","Dictionary","Tuple","Array"],
"answer":"Array"
},

{
"question":"Which uses LIFO?",
"options":["Queue","Stack","Linked List","Heap"],
"answer":"Stack"
},

{
"question":"Binary search complexity?",
"options":["O(n)","O(log n)","O(n^2)","O(1)"],
"answer":"O(log n)"
},

{
"question":"Java was developed by?",
"options":["Microsoft","Sun Microsystems","Google","IBM"],
"answer":"Sun Microsystems"
},

{
"question":"SQL stands for?",
"options":[
"Structured Query Language",
"Simple Query Language",
"Structured Question Language",
"Sequential Query Language"
],
"answer":"Structured Query Language"
},

{
"question":"Which is supervised learning?",
"options":[
"K-Means",
"Linear Regression",
"PCA",
"Apriori"
],
"answer":"Linear Regression"
}

]


# ---------- SESSION STATE ----------

if "questions" not in st.session_state:
    st.session_state.questions=random.sample(question_bank,5)

if "submitted" not in st.session_state:
    st.session_state.submitted=False


questions=st.session_state.questions



st.write(
"Answer all 5 questions and click Submit to see your score 🍀"
)


# ---------- QUESTIONS ----------

answers=[]

for i,q in enumerate(questions):

    ans=st.radio(
        f"{i+1}. {q['question']}",
        q["options"],
        index=None,
        key=f"question_{i}"
    )

    answers.append(ans)



# ---------- SUBMIT ----------

if st.button("✅ Submit Quiz"):

    st.session_state.answers=answers
    st.session_state.submitted=True



# ---------- RESULT ----------

if st.session_state.submitted:

    score=0
    unanswered=0

    for i,q in enumerate(questions):

        user_ans=st.session_state.answers[i]

        if user_ans is None:
            unanswered+=1

        elif user_ans==q["answer"]:
            score+=1


    st.divider()

    st.subheader(
        f"🎯 Your Score: {score}/{len(questions)}"
    )


    if unanswered:
        st.warning(
            f"You left {unanswered} question(s) unanswered"
        )


    if score==5:
        st.success("🏆 Perfect Score!")
        st.balloons()

    elif score>=3:
        st.success("👏 Good Job!")

    else:
        st.info("📚 Keep Practicing!")


    with st.expander("📋 Review Answers"):

        for i,q in enumerate(questions):

            user=st.session_state.answers[i]

            if user==q["answer"]:

                st.write(
                    f"✅ {i+1}. {q['question']} - {user}"
                )

            else:

                st.write(
                    f"❌ {i+1}. {q['question']}"
                )

                st.write(
                    f"Your answer: {user or 'Not answered'}"
                )

                st.write(
                    f"Correct answer: {q['answer']}"
                )



# ---------- NEW QUIZ ----------

if st.button("🔄 New Quiz"):

    st.session_state.questions=random.sample(
        question_bank,5
    )

    st.session_state.submitted=False

    for i in range(5):
        if f"question_{i}" in st.session_state:
            del st.session_state[f"question_{i}"]

    st.rerun()



# ---------- FOOTER ----------

st.markdown(
"""
<div style="text-align:center;margin-top:40px;color:#6b5745;">
Made with 💛 by <b>Bhavana</b> | Powered by Streamlit
</div>
""",
unsafe_allow_html=True
)