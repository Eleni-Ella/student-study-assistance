# Study Buddy – Personal Study Assistant

## Project Overview

Study Buddy is a personal study assistance application developed using Python. It provides students with different tools to organize their study materials, practice their knowledge, and monitor their learning progress.

The program uses `graphics.py` and `tkinter` to create interactive graphical screens.

The application includes four main features:

* Take a Note: Write and save personal study notes.
* View Saved Notes: Open and read previously saved notes.
* Take a Quiz: Complete quizzes at three different difficulty levels.
* See Progress: Review quiz scores, completion percentages, and time spent on each quiz.

\---

## Instructions

Before running the program, make sure all the required files are available in the same project folder.

### Required Files

The project should contain the following files:

* The main Python file containing the Study Buddy program.
* `question\_bank.py` – Contains the questions, answer choices, and correct answers for the three quiz levels.
* `Welcome\_background.png` – Background image for the welcome screen.
* `background.png` – Background image for the main menu.
* `Quiz\_Background.png` – Background image for the quiz selection screen.
* `graphics.py` – Graphics library used to create the graphical interface.

The program also creates the following file automatically when notes are saved:

* `study\_notes.txt` – Stores the titles and contents of saved notes.

**Important:** Do not rename the image files unless you also update their filenames in the Python code.

\---

## Running the Program

Make sure you have Python installed on your computer.

Open the project folder in your terminal and run the main Python file:

```bash
python3 your\_file\_name.py
```

Replace `your\_file\_name.py` with the actual name of your Python file.

The program should open the welcome screen.

\---

# Part 1 – Welcome Screen

The welcome screen introduces the Study Buddy application.

### What the program should do

1. Open a graphical window with the title "Welcome to your personal study assistance".
2. Display the welcome background image.
3. Display the title "WELCOME TO STUDY BUDDY".
4. Display the subtitle "Your personal study assistant".
5. Display a "Get started" button.

### User Interaction

* Click the Get Started button to continue.
* The welcome window should close.
* The main menu should appear.

### Expected Behavior

The user should not proceed to the main menu until they click the Get Started button.

\---

# Part 2 – Main Menu

The main menu provides access to the four main features of Study Buddy.

### What the program should do

1. Open the main menu window.
2. Display the background image.
3. Display the Study Buddy title and subtitle.
4. Display four buttons:

   * Take a note
   * View saved notes
   * Take a quiz
   * See progress

### User Interaction

Each button should open its corresponding feature.

|Button|Expected action|
|-|-|
|Take a note|Opens the note-taking screen.|
|View saved notes|Opens the saved notes screen.|
|Take a quiz|Opens the quiz selection screen.|
|See progress|Opens the student progress screen.|

### Expected Behavior

When a user selects an option, the main menu window should close and the selected screen should open.

\---

# Part 3 – Take a Note

This feature allows students to write and save their own study notes.

### What the program should do

1. Open the note-taking window.
2. Display a title labeled "Take a Note".
3. Provide a text field where users can enter a note title.
4. Provide a large text area where users can write their notes.
5. Display two buttons:

   * Save Note
   * Back

### User Interaction

**Saving a note:**

1. Enter a title for the note.
2. Write the note in the text area.
3. Click Save Note.
4. The program should save the note in `study\_notes.txt`.

The note should be stored with its title and content.

For example:

```text
=== Economics Notes ===
Supply and demand determine the market equilibrium.

=== Computer Science ===
Python is a programming language.
```

If the user does not enter a title, the program should automatically use "Untitled Note".

If the user tries to save an empty note, the program should display an error message:

"Cannot save an empty note."

If the note is successfully saved, the program should display a confirmation message.

**Returning to the menu:**

* Click Back.
* The note-taking window should close.
* The main menu should reopen.

### Expected Behavior

Saved notes should remain in `study\_notes.txt` even after the program is closed and reopened.

\---

# Part 4 – View Saved Notes

This feature allows students to review previously saved notes.

### What the program should do

1. Open the saved notes window.
2. Display the title "My Saved Notes".
3. Read the contents of `study\_notes.txt`.
4. Display the saved notes in a text area.
5. Make the text area read-only.
6. Display a Back to Menu button.

### User Interaction

* If saved notes exist, display their titles and contents.
* If no notes have been saved, display:

```text
You have no saved notes yet.
```

* Click Back to Menu to return to the main menu.

### Expected Behavior

Users should be able to read their saved notes but should not be able to edit them from this screen.

The program should also handle the situation where `study\_notes.txt` does not exist yet.

# Part 5 – Take a Quiz

This feature allows students to test their knowledge of Python programming through multiple-choice questions organized into three difficulty levels.

### What the program should do

1. Open the take a take a quiz window.
2. Display the background image.
3. Display three buttons: Level 1, Level 2, and Level 3.
4. Open the corresponding quiz window when a level is selected.
5. Display one question at a time with four answer choices (A, B, C, and D).
6. Provide immediate feedback after an answer is selected.
7. Display the correct answer if the user selects an incorrect answer.
8. Display a Next button.
9. Keep track of the number of correct answers and the time taken to complete the quiz.
10. Store the student's results after completing the level.
11. Close the quiz window and return to the main menu.

### User Interaction

|Button|Expected action|
|-|-|
|Level 1|Opens the Level 1 quiz.|
|Level 2|Opens the Level 2 quiz.|
|Level 3|Opens the Level 3 quiz.|
|A, B, C, or D|Selects an answer and displays feedback.|
|Next|Displays the next question or returns to the main menu if the quiz is completed|

### Expected Behavior

The selected quiz level should open and display questions in order. Each question should only be answered once. Immediate feedback should appear after each answer.

Clicking Next before selecting an answer should not advance the quiz. Clicking outside the buttons should not trigger any action.

After the last question, clicking Next should store the student's results and return to the main menu.

Retaking a level should replace the previous results for that level.

# Part 5 – See Progress

This feature allows students to view their quiz performance across all three levels.

### What the program should do

1. Open the student progress window.
2. Display the title "Student Progress".
3. Display all three levels side by side.
4. Check whether the student has completed each level.
5. Display the following information for each completed level:
Score
Time taken in minutes and seconds
Percentage of correct answers
6. Display "Not completed yet" for levels that have not been completed.
7. Display a Back to Menu button.

### User Interaction

|Button|Expected action|
|-|-|
|See progress|Opens the student progress screen|
|Back to menu |Closes the progress window and returns to main menu|

### Expected Behavior

When the user selects See progress, the program should retrieve and display the stored quiz results for each completed level.

Levels that have not been completed should display "Not completed yet."

Retaking a quiz should replace the previous results for that level with the most recent results.

The student's progress should remain available throughout the current program session.

Clicking outside the button should not trigger any action.

Clicking Back to Menu should close the progress window and reopen the main menu.

\---

