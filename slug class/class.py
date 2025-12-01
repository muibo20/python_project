class Question :
    def __init__(self,q_text,q_answer):
        self.text = q_text
        self.answer = q_answer
        

class QuizClass :
    def __init__(self,q_list):
        self.question_number = 0
        self.question_list = q_list
        self.score = 0

        
    def still_has_questions (self):
        return self.question_number < len(self.question_list)


    def next_question(self):
        current_question = self.question_list [self.question_number] #difficult concept
        self.question_number +=1
        user_answer = input(f"Q.{self.question_number}:{current_question.text} (true/false) ")
        self.check_answer(user_answer,current_question.answer)


    def check_answer(self,user_answer,correct_answer):
        if user_answer == correct_answer :
          self.score +=1
          print("your answer is right")
        else:
            print("oops!,You have done a mistake ")
        print(f"the correct answer was {question_answer}")
        print(f"your current score is {self.score}/{self.question_number}")


question_data = [
    {"text":"A slugs blood is green ." , "answer" : "true"},
    {"text" : "The loudest animal is the african elephant ." , "answer" : "false"} ,
    {"text" : "Approximately one quarter of the human bones are in the feet" , "answer" : "true"}
]

question_bank = []
for question in question_data :
    question_text = question["text"]
    question_answer = question["answer"]
    new_question = Question(question_text,question_answer)
    question_bank.append(new_question)


quiz = QuizClass(question_bank)


while quiz.still_has_questions:
  quiz.next_question()
