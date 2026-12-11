
from graphics import *
import tkinter as tk



# Creates a rectangular button and places its label in the center.
def create_buttons(width, height, color, xloc, yloc, label, win):
    rec = Rectangle(Point(xloc - width//2, yloc - height//2),
                    Point(xloc + width//2, yloc + height//2))
    rec.setFill(color)
    rec.setOutline("white")
    rec.draw(win)

    text = Text(Point(xloc, yloc), label)
    text.setTextColor("white")
    text.setFace("times roman")
    text.setSize(18)
    text.draw(win)

    return rec



# Creates a title at the given position with the selected font size and color.
def create_title(xloc, yloc, message, size, color, win):
    title = Text(Point(xloc, yloc), message)
    title.setSize(size)
    title.setTextColor(color)
    title.setStyle("italic")
    title.setFace("times roman")
    title.draw(win)

    return title


# Displays the welcome screen and waits until the user clicks Get Started.
def welcome_screen():
    welcome_win = GraphWin("Welcome to your personal study assistance", 1000, 700)

    # Adds the background image and welcome messages to the window.
    background = Image(Point(500, 350), "Welcome_background.png")
    background.draw(welcome_win)

    create_title(480, 180, "WELCOME TO STUDY BUDDY", 32, "purple", welcome_win)
    create_title(480, 260, "Your personal study assistant", 32, "purple", welcome_win)

    create_buttons(250, 60, "light blue", 480, 350, "Get started →", welcome_win)

    # Checks whether the user clicks inside the Get Started button.
    started = False

    while not started:
        pt = welcome_win.getMouse()
        x = pt.getX()
        y = pt.getY()

        if 355 <= x <= 605 and 320 <= y <= 380:
            started = True

    welcome_win.close()


<<<<<<< HEAD
        elif 424.5 <= x <= 575.5 and 570 <= y <= 630:
            quiz_win.close()
            level_2_screen()
            return
        
        elif 724.5 <= x <= 875.5 and 570 <= y <= 630:
            quiz_win.close()
            level_3_screen()
            return
    
def level_1_screen():
    level_1_win = GraphWin("Level 1", 1000,700)
    level_1_win.setBackground("white")
    questions = {1: { "question":"What do you need to do to create a copy of someone else's repository in your GitHub account?", "A":"Add", "B":"Pull","C":"Fork","D":"Commit", "Answer": "C"}}
    locations = {
        "A": Point(300, 150),
        "B": Point(300, 300),
        "C": Point(300, 450),
        "D": Point(300, 600)}
    boxes = {
    "A": Rectangle(Point(190, 140), Point(210, 160)),
    "B": Rectangle(Point(190, 290), Point(210, 310)),
    "C": Rectangle(Point(190, 440), Point(210, 460)),
    "D": Rectangle(Point(190, 590), Point(210, 610))
}
    question_text = Text(Point(500, 100), questions[1]["question"])
    question_text.setSize(12)
    question_text.draw(level_1_win)
    for choice in boxes:
        boxes[choice].draw(level_1_win)
        
        answer_text = Text(locations[choice],
                           choice + ". " + questions[1][choice])
        answer_text.setSize(12)
        answer_text.draw(level_1_win)
    
    buttons = []
    buttons.append(create_buttons(150, 60, "light blue", 875, 645, "Next", level_1_win))
#def level_2():
#def level_3():
    
=======
# Displays the main menu and opens the feature selected by the user.
>>>>>>> 711495e9c012561ac1ad45647849774f5b70502c
def menu_screen():
    win = GraphWin("Study Buddy", 1000, 700)

    # Adds the background image, title, and four main menu buttons.
    background = Image(Point(500, 350), "background.png")
    background.draw(win)

    create_title(400, 30, "Study Buddy", 32, "purple", win)
    create_title(400, 80, "Your personal assistance", 32, "purple", win)

    buttons = []
    buttons.append(create_buttons(250, 60, "light blue", 400, 200, "Take a note", win))
    buttons.append(create_buttons(250, 60, "light blue", 400, 300, "View saved notes", win))
    buttons.append(create_buttons(250, 60, "light blue", 400, 400, "Take a quiz", win))
    buttons.append(create_buttons(250, 60, "light blue", 400, 500, "See progress", win))

    # Checks the mouse position to identify which menu option was selected.
    while True:
        pt = win.getMouse()
        x = pt.getX()
        y = pt.getY()

        if 275 <= x <= 525 and 170 <= y <= 230:
            win.close()
            note_screen()
            return

        elif 275 <= x <= 525 and 270 <= y <= 330:
            win.close()
            saved_notes_screen()
            return

        elif 275 <= x <= 525 and 370 <= y <= 430:
            win.close()
            quiz_screen()
            return

        elif 275 <= x <= 525 and 470 <= y <= 530:
            win.close()
            #progress_screen()
            return

def note_screen():
    note_win = GraphWin("Study Buddy - Take a Note", 1000, 700)
    note_win.setBackground("white")
    
    create_title(500, 40, "Take a Note", 30, "purple", note_win)
    
    title_label = Text(Point(100, 110), "Note Title:")
    title_label.setSize(14)
    title_label.draw(note_win)
    
    title_entry = Entry(Point(500, 110), 40)
    title_entry.draw(note_win)
    
    # Visual border for the note area
    note_box = Rectangle(Point(100, 160), Point(900, 580))
    note_box.setOutline("light gray")
    note_box.setFill("white")
    note_box.draw(note_win)
    
    # Embed a native Tkinter multi-line Text box inside note_box (x: 100-900, y: 160-580)
    text_widget = tk.Text(
        note_win,
        font=("Helvetica", 14),
        wrap="word",            # Automatically wraps full words at the right edge
        bd=0,                   # Removes default Tkinter border so it blends with note_box
        highlightthickness=0,   # Removes focus ring
        bg="white",
        fg="black"
    )
    text_widget.place(x=110, y=170, width=780, height=400)
    
    # Status message for user feedback
    status_msg = Text(Point(500, 670), "")
    status_msg.setSize(12)
    status_msg.setTextColor("green")
    status_msg.draw(note_win)
    
    create_buttons(105, 30, "light blue", 300, 630, "Save Note", note_win)
    create_buttons(100, 30, "light blue", 700, 630, "Back", note_win)

    while True:
        try:
            click = note_win.getMouse()
        except GraphicsError:
            break  # User closed the window

        cx, cy = click.getX(), click.getY()

        # Clicked "Save Note" button (centered at 300, 630; width 105, height 30)
        if 247.5 <= cx <= 352.5 and 615 <= cy <= 645:
            title = title_entry.getText().strip() or "Untitled Note"
            # "1.0" = line 1, char 0; "end-1c" = everything except the trailing auto-newline
            full_note = text_widget.get("1.0", "end-1c").strip()
            
            if full_note:
                with open("study_notes.txt", "a", encoding="utf-8") as f:
                    f.write(f"=== {title} ===\n{full_note}\n\n")
                status_msg.setTextColor("green")
                status_msg.setText(f"Saved '{title}'!")
            else:
                status_msg.setTextColor("red")
                status_msg.setText("Cannot save an empty note.")

        # Clicked "Back" button (centered at 700, 630; width 100, height 30)
        elif 650 <= cx <= 750 and 615 <= cy <= 645:
            # Remove the Tkinter widget cleanly before closing GraphWin
            text_widget.destroy()
            note_win.close()
            break

# Allows the user to enter a note title and write content to save for later.
def note_screen():
    note_win = GraphWin("Study Buddy - Take a Note", 1000, 700)
    note_win.setBackground("white")

    create_title(500, 40, "Take a Note", 30, "purple", note_win)

    # Creates a title label and an entry field for the note's name.
    title_label = Text(Point(100, 110), "Note Title:")
    title_label.setSize(14)
    title_label.draw(note_win)

    title_entry = Entry(Point(500, 110), 40)
    title_entry.draw(note_win)

    # Draws a border around the area where the user will write the note.
    note_box = Rectangle(Point(100, 160), Point(900, 580))
    note_box.setOutline("light gray")
    note_box.setFill("white")
    note_box.draw(note_win)

    # Uses a Tkinter text box to allow the user to write multiple lines.
    text_widget = tk.Text(
        note_win,
        font=("Times New Roman", 14),
        wrap="word",            # Moves whole words to the next line.
        bd=0,                   # Removes the default text box border.
        highlightthickness=0,   # Removes the focus outline.
        bg="white",
        fg="black"
    )
    text_widget.place(x=110, y=170, width=780, height=400)

    # Displays a message to tell the user whether the note was saved.
    status_msg = Text(Point(500, 670), "")
    status_msg.setSize(12)
    status_msg.setTextColor("green")
    status_msg.draw(note_win)

    create_buttons(105, 30, "light blue", 300, 630, "Save Note", note_win)
    create_buttons(100, 30, "light blue", 700, 630, "Back", note_win)

    # Waits for the user to click Save Note or Back.
    while True:
        try:
            click = note_win.getMouse()
        except GraphicsError:
            break  # Stops the loop if the user closes the window.

        cx, cy = click.getX(), click.getY()

        # Gets the title and content, then saves the note in study_notes.txt.
        if 247.5 <= cx <= 352.5 and 615 <= cy <= 645:
            title = title_entry.getText().strip() or "Untitled Note"

            # Gets all the text except the extra newline added by Tkinter.
            full_note = text_widget.get("1.0", "end-1c").strip()

            if full_note:
                with open("study_notes.txt", "a", encoding="utf-8") as f:
                    f.write(f"=== {title} ===\n{full_note}\n\n")

                status_msg.setTextColor("green")
                status_msg.setText(f"Saved '{title}'!")
            else:
                status_msg.setTextColor("red")
                status_msg.setText("Cannot save an empty note.")

        # Removes the Tkinter text box and closes the note window.
        elif 650 <= cx <= 750 and 615 <= cy <= 645:
            text_widget.destroy()
            note_win.close()
            menu_screen()
            break


# Opens the saved notes file and displays its contents on the screen.
def saved_notes_screen():

    saved_win = GraphWin("Study Buddy - Saved Notes", 1000, 700)
    saved_win.setBackground("white")

    create_title(500, 40, "My Saved Notes", 30, "purple", saved_win)

    # Creates a text area where previously saved notes will be displayed.
    notes_box = tk.Text(
        saved_win,
        font=("Times New Roman", 14),
        wrap="word",
        bg="white",
        fg="black",
        bd=1,
        relief="solid"
    )

    notes_box.place(x=100, y=100, width=800, height=450)

    # Opens the file and reads all saved notes to display them.
    try:
        with open("study_notes.txt", "r", encoding="utf-8") as f:
            saved_notes = f.read()

        if saved_notes.strip():
            notes_box.insert("1.0", saved_notes)
        else:
            notes_box.insert("1.0", "You have no saved notes yet.")

    except FileNotFoundError:
        # Displays a message if the user has not saved any notes yet.
        notes_box.insert("1.0", "You have no saved notes yet.")

    # Makes the text area read-only so saved notes cannot be changed here.
    notes_box.config(state="disabled")

    # Adds a button that allows the user to return to the main menu.
    create_buttons(160, 40, "light blue", 500, 620,
                   "Back to Menu", saved_win)

    # Checks whether the user clicks Back to Menu.
    while True:
        try:
            pt = saved_win.getMouse()
        except GraphicsError:
            break

        x = pt.getX()
        y = pt.getY()

        if 440 <= x <= 560 and 600 <= y <= 640:
            saved_win.close()
            menu_screen()
            return


# Displays three quiz levels and opens the level selected by the user.
def quiz_screen():
    quiz_win = GraphWin("Quiz", 1000, 700)

    # Creates three buttons to let the user choose a quiz difficulty level.
    buttons = []
    buttons.append(create_buttons(150, 60, "light blue", 200, 600, "Level 1", quiz_win))
    buttons.append(create_buttons(150, 60, "light blue", 500, 600, "Level 2", quiz_win))
    buttons.append(create_buttons(150, 60, "light blue", 800, 600, "Level 3", quiz_win))

    # Identifies the selected level based on where the user clicks.
    while True:
        pt = quiz_win.getMouse()
        x = pt.getX()
        y = pt.getY()

        if 124.5 <= x <= 275.5 and 570 <= y <= 630:
            quiz_win.close()
            #level_1_screen()
            return

        elif 424.5 <= x <= 575.5 and 570 <= y <= 630:
            quiz_win.close()
            #level_2_screen()
            return

        elif 724.5 <= x <= 875.5 and 570 <= y <= 630:
            quiz_win.close()
            #level_3_screen()
            return


# def level_1_screen():
# def level_2_screen():
# def level_3_screen():



def progress_screen():
    
    progress_win = GraphWin("Study Buddy - My Progress", 1000, 700)
    progress_win.setBackground("white")

    # Title
    title = Text(Point(500, 50), "My Learning Progress")
    title.setSize(30)
    title.setTextColor("purple")
    title.setFace("times roman")
    title.draw(progress_win)

    # Read quiz results
    results = []

    try:
        with open("quiz_results.txt", "r") as file:
            for line in file:
                level, score = line.strip().split(",")
                results.append((int(level), int(score)))
    except FileNotFoundError:
        pass

    # Calculate overall average
    if results:
        total_score = sum(score for level, score in results)
        average = (total_score / (len(results) * 5)) * 100
    else:
        average = 0

    # Display statistics
    Text(Point(250, 140), "Quizzes Completed").draw(progress_win)
    Text(Point(250, 180), str(len(results))).draw(progress_win)

    Text(Point(500, 140), "Average Score").draw(progress_win)
    Text(Point(500, 180), f"{average:.1f}%").draw(progress_win)

    # Performance by level
    heading = Text(Point(500, 270), "Performance by Level")
    heading.setSize(22)
    heading.setTextColor("purple")
    heading.draw(progress_win)

    for level in range(1, 4):
        scores = []

        for quiz_level, score in results:
            if quiz_level == level:
                scores.append(score)

        if scores:
            avg = sum(scores) / len(scores)
            message = f"{avg:.1f}/5"
        else:
            message = "Not attempted"

        y = 340 + (level - 1) * 70

        Text(Point(350, y), f"Level {level}").draw(progress_win)

        score_text = Text(Point(650, y), message)
        score_text.setTextColor("purple")
        score_text.draw(progress_win)

    # Feedback
    if not results:
        feedback = "Take a quiz to start tracking your progress!"
    elif average >= 80:
        feedback = "Excellent work! Keep it up!"
    elif average >= 60:
        feedback = "Good job! Keep practicing!"
    else:
        feedback = "Keep practicing. You can improve!"

    feedback_text = Text(Point(500, 570), feedback)
    feedback_text.setTextColor("green")
    feedback_text.draw(progress_win)

    # Back button
    back = Rectangle(Point(420, 620), Point(580, 660))
    back.setFill("light blue")
    back.draw(progress_win)

    back_text = Text(Point(500, 640), "Back to Menu")
    back_text.draw(progress_win)

    # Handle button click
    while True:
        try:
            click = progress_win.getMouse()
        except GraphicsError:
            break

        x = click.getX()
        y = click.getY()

        if 420 <= x <= 580 and 620 <= y <= 660:
            progress_win.close()
            menu_screen()
            return



# Starts the program by displaying the welcome screen and then the main menu.
def main():
    welcome_screen()
    menu_screen()
<<<<<<< HEAD
    note_screen()
    quiz_screen()
    level_1_screen()


    









=======
>>>>>>> 711495e9c012561ac1ad45647849774f5b70502c


if __name__ == "__main__":
    main()