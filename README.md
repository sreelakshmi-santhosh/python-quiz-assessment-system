# Python Quiz & Assessment System

A Python-based quiz application that allows users to test their Python knowledge through multiple-choice questions at different difficulty levels.

## Project Overview

This project is built using Python. It loads questions from a CSV file, presents them randomly based on the selected difficulty level, evaluates answers, calculates scores, and stores quiz results in a JSON file.

## Features

- Three difficulty levels: Beginner, Intermediate and Advanced.
- Question bank containing 45 Python questions.
- Random question selection.
- User-defined number of questions per attempt.
- Input validation for user responses.
- Automatic score and percentage calculation.
- Displays the correct answer when a response is incorrect.
- Saves multiple quiz attempts in a JSON file.

## Technologies Used

- **Python** – Main programming language.
- **CSV** – Stores the question bank.
- **JSON** – Stores quiz results.
- **Random module** – Randomises question order.

## Project Structure

``` text
Python-Quiz-Assessment-System/
│
├── main.py
├── questions.csv
├── results.json
├── README.md
└── .gitignore
```

## How to Run

1. Clone or download this repository.
2. Make sure Python 3 is installed.
3. Open the project folder in VS Code or a terminal.
4. Run the following command:

``` bash
python3 main.py
```

5. Enter your name.
6. Select a difficulty level.
7. Choose the number of questions you want to attempt.
8. Answer the questions and view your final score.

## Question Distribution

| Difficulty | Number of Questions |
| --- | ---: |
| Beginner | 20 |
| Intermediate | 15 |
| Advanced | 10 |
| **Total** | **45** |

## Learning Outcomes

Through this project, I practised:

- Working with CSV and JSON files.
- Using Python lists and dictionaries.
- Handling user input and invalid entries.
- Using loops and conditional statements.
- Applying exception handling.
- Generating randomised question sequences.

## Future Improvements

- Develop a web-based interface.
- Add a quiz performance dashboard.
- Include more questions and programming topics.
