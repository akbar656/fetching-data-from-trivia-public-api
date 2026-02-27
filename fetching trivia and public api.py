import requests
import random
import html

#education - focused categories (general knowledge, science, history. etc)

EDUCATION_CATEGORY_ID = 9 #General knowledge category (Most educational)

API_URL = f"https://opentdb.com/api.php?amount=10&category={EDUCATION_CATEGORY_ID}&type=multiple"

def get_education_questions():

    response = requests.get(API_URL)
    if response.status_code == 200:
        data = response.json()
        if data["response_code"] == 0 and data['results']:
            return data['results']
        
    return None

def run_quiz():
    questions = get_education_questions()
    if not questions:
        print("failed to fetch educationl questions")

        return
    
    score = 0
    print("Welcomme to the Education QUIZ!\n")

    for i, q in enumerate(questions, 1):
        #decode HTML entities and prepare options

        question = html.unescape(q['question'])

        correct = html.unescape(q['correct_answer'])

        incorrects = [html.uncescape(a) for a in q['incorrect_answers']]

        #create and shuffle options

        options = incorrects +[correct]
        random.shuffle(options)

        #display question.
        print(f"Question {i}: {question}")
        for idx, option in enumerate(options,1): 
            print(f" {idx}. {option}")



        #get and validate answer

        while True:
            try:
                choice = int(input("\n Your anwer (1-4) "))
                if 1 <= choice <=4:
                    break
            except ValueError:
                pass
            print("Invalid input! please enter 1-4")

            #check answer
        if options[choice-1] == correct:
            print("✔️ Correct!\n")
            score += 1
        else:
            print(f"❌ WRONG! Correct answer: {correct}\n")

    print(f"Final score: {score}/{len(questions)}")
    print(f"Percentage: {score/len(questions)*100:.1f}%")

if __name__ == "__main__":
    run_quiz()


