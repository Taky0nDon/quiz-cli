from pathlib import Path
from string import ascii_lowercase
from time import time
from sys import argv
from random import shuffle
from os import system

QUESTION_FILES_PATH = argv[1]
QUESTION_FILES = []
with open(QUESTION_FILES_PATH) as question_files:
    question_files_locations = question_files.read().strip().split("\n")
    for location in question_files_locations:
        print(location)
        path_to_questions, quiz = location.split(maxsplit=1)
        QUESTION_FILES.append((path_to_questions, quiz))

def get_questions(path_to_question_file: Path) -> list[tuple[str, str, str]]:
    with open(path_to_question_file) as questions:
        raw_questions = questions.read().strip()
    list_of_questions = raw_questions.split("\n\n")
    prepared_questions = []
    for raw_question in list_of_questions:
        try:
            question, possible_answers, correct_answer = raw_question.split("\n")
        except:
            print(f"Something went wrong when trying to parse {raw_question}")
        possible_answers = { ltr:ans for (ltr, ans) in zip(ascii_lowercase, possible_answers.split(":")) }
        prepared_questions.append(tuple([question, possible_answers, correct_answer]))
    return prepared_questions

def display_question(question) -> None:
        print(question)
        for _ in range(len(possible_answers)):
            letter = ascii_lowercase[_]
            print(letter.upper(),
                  possible_answers[letter]
                  )

if __name__ == "__main__":
    report_file_name = f"quiz_report_{time()}"
    for question_file_path, quiz_number in QUESTION_FILES:
        list_of_questions = get_questions(question_file_path)
        shuffle(list_of_questions)
        total_questions = len(list_of_questions)
        questions_answered_incorrectly = []
        for idx, question in enumerate(list_of_questions):
            print(f"Currently displaying questions for {quiz_number}")
            question, possible_answers, correct_answer = question
            display_question(question)
            submitted = "".join(sorted(input("Enter your answer: ").strip()))
            if submitted.lower() != correct_answer.lower():
                print(f"That is wrong. The answer was {correct_answer}")
                with open(report_file_name, "a") as got_wrong:
                    got_wrong.write(f"{quiz_number} {question}\n")
            else:
                print("That's right!")
            input("Hit enter to continue.")
            system("cls")
        correct_answers = total_questions - len(questions_answered_incorrectly)
        print("You answered {correct_answers} out of {total_questions} correctly! Score: {correct_answers / total_questions:2f}%")
