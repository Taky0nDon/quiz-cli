from pathlib import Path
from string import ascii_lowercase
from time import time
from sys import argv
from random import shuffle
from os import system

MASTER_QUESTION_FILE_PATH = argv[1]

def get_question_file_paths(master_question_file_path: str) -> list[tuple[str, str]]:
    question_file_paths = []
    with open(master_question_file_path) as master_file:
        question_files_locations = [_.strip() for _ in master_file.readlines()]
        for location in question_files_locations:
            print(location)
            path_to_questions, quiz = location.split(maxsplit=1)
            question_file_paths.append((path_to_questions, quiz))
    return question_file_paths

def get_all_questions(master_question_file_path) -> list[tuple[str]]:
    all_questions = []
    for question_file_path, question_description in get_question_file_paths(MASTER_QUESTION_FILE_PATH):
        questions_data = get_questions(question_file_path)
        all_questions.extend((_, question_description) for _ in questions_data)
    shuffle(all_questions)
    return all_questions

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

def display_question(question, question_description) -> None:
        print(f"Currently displaying questions for {question_description}")
        print(question)
        for _ in range(len(possible_answers)):
            letter = ascii_lowercase[_]
            print(letter.upper(),
                  possible_answers[letter]
                  )

def log_incorrect_answers(log_file_path, question_description, question_text):
    with open(log_file_path, "a") as got_wrong:
        got_wrong.write(f"{question_description} {question}\n")

if __name__ == "__main__":
    report_file_name = f"quiz_report_{time()}"
    all_questions = get_all_questions(MASTER_QUESTION_FILE_PATH)
    total_questions = len(all_questions)
    num_wrong = 0
    for question, question_description in all_questions:
        question, possible_answers, answer = question
        display_question(question, question_description)
        user_answer = "".join(sorted(input("Enter your answer: ").strip()))
        if user_answer.lower() != answer.lower():
            print(f"That is wrong. The answer was {answer}.")
            num_wrong += 1
            log_incorrect_answers(f"quiz_time()",
                                  question_description,
                                  question)
        else:
            print("That's right!")
        input("Hit enter to continue.")
        system("cls")
    correct_answers = total_questions - num_wrong
    print(f"You answered {correct_answers} out of {total_questions} correctly! Score: {correct_answers / total_questions:2f}%")
