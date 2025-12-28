from tkinter import *
from quiz_brain import QuizBrain
import random

THEME_COLOR = "#1A1A2E"  # Deep Dark Blue
CARD_COLOR = "#16213E"   # Darker Blue
ACCENT_COLOR = "#E94560" # Pinkish Red
TEXT_COLOR = "#FFFFFF"

class QuizInterface:
    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.window = Tk()
        self.window.title("Team Guesser / Trivia")
        self.window.config(padx=20, pady=20, bg=THEME_COLOR)
        
        # Header
        self.header_label = Label(text="TEAM GUESSER", fg=ACCENT_COLOR, bg=THEME_COLOR, font=("Arial", 24, "bold"))
        self.header_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        self.score_label = Label(text="Score: 0", fg=TEXT_COLOR, bg=THEME_COLOR, font=("Arial", 12))
        self.score_label.grid(row=1, column=1, sticky="e")

        self.canvas = Canvas(width=300, height=250, bg=CARD_COLOR, highlightthickness=0)
        self.question_text = self.canvas.create_text(
            150, 
            125, 
            width=280, 
            text="Some Question Text", 
            fill=TEXT_COLOR,
            font=("Arial", 18, "italic")
        )
        self.canvas.grid(row=2, column=0, columnspan=2, pady=30)

        # Buttons for multiple choice
        self.choice_buttons = []
        for i in range(4):
            btn = Button(
                text=f"Choice {i+1}", 
                font=("Arial", 12, "bold"),
                bg=ACCENT_COLOR,
                fg=TEXT_COLOR,
                activebackground="#0f3460",
                activeforeground=TEXT_COLOR,
                highlightthickness=0, 
                bd=0,
                width=20,
                height=2,
                command=lambda i=i: self.check_answer(i)
            )
            btn.grid(row=3 + (i//2), column=i%2, pady=10, sticky="ew", padx=10)
            self.choice_buttons.append(btn)

        self.get_next_question()

        self.window.mainloop()

    def get_next_question(self):
        self.canvas.config(bg=CARD_COLOR)
        self.score_label.config(text=f"Score: {self.quiz.score}")
        
        if self.quiz.still_has_questions():
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text, text=q_text)
            
            # Get and shuffle answers
            question = self.quiz.current_question
            answers = question.incorrect_answers + [question.answer]
            random.shuffle(answers)
            
            # Update buttons
            for i, btn in enumerate(self.choice_buttons):
                if i < len(answers):
                    btn.config(text=answers[i], state="normal", bg=ACCENT_COLOR)
                else:
                    btn.config(text="", state="disabled", bg=THEME_COLOR)
        else:
            self.canvas.itemconfig(self.question_text, text="You've reached the end of the quiz.")
            for btn in self.choice_buttons:
                btn.config(state="disabled", bg=THEME_COLOR)

    def check_answer(self, index):
        user_answer = self.choice_buttons[index].cget("text")
        is_correct = self.quiz.check_answer(user_answer)
        self.give_feedback(is_correct)

    def give_feedback(self, is_correct):
        if is_correct:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000, self.get_next_question)
