import streamlit as st
import random

st.title("Rock Paper Scissors")

choices = ["rock", "paper", "scissors"]

user = st.selectbox("Choose one", choices)

if st.button("Play"):
    computer = random.choice(choices)

    st.write("Computer chose:", computer)

    if user == computer:
        st.success("Tie!")
    elif (
        (user == "rock" and computer == "scissors") or
        (user == "paper" and computer == "rock") or
        (user == "scissors" and computer == "paper")
    ):
        st.success("You Win!")
    else:
        st.error("You Lose!")