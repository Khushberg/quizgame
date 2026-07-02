
class QuizBrain:
    def __init__(self,q_list):
        self.question_number = 0
        self.question_list = q_list
        self.total_answer_you_got_correct = 0

    def still_has_questions(self):
        if self.question_number < len(self.question_list):
            return True
        else:
            return False

    def check_answer(self,user_answer,correct_answer):
        if user_answer == correct_answer:
            self.total_answer_you_got_correct+=1
        else:
            self.total_answer_you_got_correct+=0
        print(f"you got {self.total_answer_you_got_correct} answers correct")





    def next_question(self):
        current_question=self.question_list[self.question_number]
        self.question_number+=1
        given_answer=input(f"Q.{self.question_number}: {current_question.text}(True/False)")
        self.check_answer(given_answer,current_question.answer)
