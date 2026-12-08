from graphics import *




def create_buttons(width, height,color,xloc,yloc,label,win):
    rec = Rectangle(Point(xloc - width//2 ,yloc - height//2 ), Point(xloc + width//2 , yloc + height//2))
    rec.setFill(color)
    rec.setOutline("white")
    rec.draw(win)
    
    text = Text(Point(xloc,yloc), label)
    text.setTextColor("white")
    text.setFace("times roman")
    text.setSize(18)
    text.draw(win)
    
    return rec



def create_title(xloc,yloc,message,size,color,win):
    title = Text(Point(xloc, yloc), message)
    title.setSize(size)
    title.setTextColor(color)
    title.setStyle("italic")
    title.setFace("times roman")
    title.draw(win)

    return title




def welcome_screen():
    welcome_win = GraphWin( "Welcome to your personal study assistance",1000,700)
    background = Image(Point(500, 350),"Welcome_background.png")
    background.draw(welcome_win)
    
    create_title(480,180,"WELCOME TO STUDY BUDDY",32,"purple",welcome_win)
    create_title(480,260,"Your personal study assistant",32,"purple",welcome_win)
    
    create_buttons(250,60,"light blue",480,350,"Get started →",welcome_win)
    
#     pt = welcome_win.getMouse()
#     x = pt.getX()
#     y = pt.getY()
    
    started = False

    while not started:
        pt = welcome_win.getMouse()
        x = pt.getX()
        y = pt.getY()

        if 355 <= x <= 605 and 320 <= y <= 380:
            started = True

    welcome_win.close()
def quiz_screen():    
    quiz_win = GraphWin("Quiz", 1000,700)
    background = Image(Point(500, 350), "Quiz_Background.png")
    background.draw(quiz_win)
    
    
    buttons = []
    buttons.append(create_buttons(150, 60, "light blue", 200, 600,"Level 1", quiz_win))
    buttons.append(create_buttons(150, 60, "light blue", 500, 600,"Level 2", quiz_win))
    buttons.append(create_buttons(150, 60, "light blue", 800, 600,"Level 3", quiz_win))
    
    while True:
        pt = quiz_win.getMouse()
        x = pt.getX()
        y = pt.getY()

        if 124.5 <= x <= 275.5 and 570 <= y <= 630:
            quiz_win.close()
            level_1_screen()
            return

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
    
def menu_screen():
    win = GraphWin( "Study Buddy" , 1000, 700)
    
    background = Image(Point(500, 350), "background.png")
    background.draw(win)
    
    
    create_title(400,30,"Study Buddy",32,"purple",win)
    create_title(400,80,"Your personal assistance",32,"purple",win)
    
    
    buttons = []
    buttons.append(create_buttons(250, 60, "light blue", 400, 200,"Take a note", win))
    buttons.append(create_buttons(250, 60, "light blue", 400, 300,"View saved notes", win))
    buttons.append(create_buttons(250, 60, "light blue", 400, 400,"Take a quiz", win))
    buttons.append(create_buttons(250, 60, "light blue", 400, 500,"See progress", win))
    buttons.append(create_buttons(250, 60, "light blue", 400, 600,"Reminder of due dates", win))
    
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
            progress_screen()
            return

        elif 275 <= x <= 525 and 570 <= y <= 630:
            win.close()
            reminder_screen()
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


# def note_screen():
#     
#     
#     
# def saved_notes_screen():
#     
#     
#     
# def quiz_screen():
   
# 
# 
# def progress_screen():
#     
#     
#     
# def reminder_screen():

def main():
    
    welcome_screen()
    menu_screen()
    note_screen()
    quiz_screen()
    level_1_screen()


    











if __name__ == "__main__":
    main()