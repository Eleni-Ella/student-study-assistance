from graphics import *





def create_buttons(width, height,color,xloc,yloc,win):
    rec = Rectangle(Point(xloc - width//2 ,yloc - height//2 ), Point(xloc + width//2 , yloc + height//2))
    rec.setFill(color)
    rec.setOutline("white")
    rec.draw(win)
    
    text1 = Text(Point(400,200), "Take a note")
    text1.setTextColor("white")
    text1.setFace("times roman")
    text1.setSize(18)
    text1.draw(win)
    
    text2 = Text(Point(400,300), "View saved notes")
    text2.setTextColor("white")
    text2.setFace("times roman")
    text2.setSize(18)
    text2.draw(win)
    
    text3 = Text(Point(400,400), "Take a quiz")
    text3.setTextColor("white")
    text3.setFace("times roman")
    text3.setSize(18)
    text3.draw(win)
    
    text4 = Text(Point(400,500), "See progress")
    text4.setTextColor("white")
    text4.setFace("times roman")
    text4.setSize(18)
    text4.draw(win)
    
    text5 = Text(Point(400,600), "Reminder of due dates")
    text5.setTextColor("white")
    text5.setFace("times roman")
    text5.setSize(18)
    text5.draw(win)
    return rec




def main():
    
    win = GraphWin( "Studdy Buddy" , 1000, 700)
    
    background = Image(Point(500, 350), "background.png")
    background.draw(win)
    
    
    tl = Text(Point(400,30), "Study buddy")
    tl.setSize(32)
    tl.setTextColor("purple")
    tl.setStyle("italic")
    tl.setFace("times roman")
    tl.draw(win)
    
    
    tl2 = Text(Point(400,80), "Your personal assistance")
    tl2.setSize(28)
    tl2.setTextColor(color_rgb(45,40,65))
    tl2.setStyle("italic")
    tl2.setFace("times roman")
    tl2.draw(win)
    

    buttons = []
    buttons.append(create_buttons(250, 60, "light blue", 400, 200, win))
    buttons.append(create_buttons(250, 60, "light blue", 400, 300, win))
    buttons.append(create_buttons(250, 60, "light blue", 400, 400, win))
    buttons.append(create_buttons(250, 60, "light blue", 400, 500, win))
    buttons.append(create_buttons(250, 60, "light blue", 400, 600, win))
    










if __name__ == "__main__":
    main()