from question_model import Question
from data import question_data

question_bank = []

for i in question_data:
    question_text = i["text"]
    question_ans = i["answer"]
    new_question = Question(question_text, question_ans)
    question_bank.append(new_question)


