from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = []

for i in question_data:
    question_text = i["text"]
    question_ans = i["answer"]
    new_question = Question(question_text, question_ans)
    question_bank.append(new_question)


quiz = QuizBrain(question_bank)


end_game = False
while end_game == False:
    if quiz.still_has_questions() == True:
        print("You've completed the quiz")
        print(f'Your final score was: {quiz.score}/{quiz.question_number}\n')
        end_game = True
        
    else:
        quiz.next_question()
