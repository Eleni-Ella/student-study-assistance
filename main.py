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


    











if __name__ == "__main__":
    main()