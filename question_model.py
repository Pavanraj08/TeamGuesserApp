import html

class Question:
    def __init__(self, q_text, q_answer, q_incorrect_answers=None):
        self.text = html.unescape(q_text)
        self.answer = html.unescape(q_answer)
        self.incorrect_answers = [html.unescape(ans) for ans in (q_incorrect_answers or [])]
