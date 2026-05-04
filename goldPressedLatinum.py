''' goldPressedLatinum.py 
CSCI-195
HW 5
Alexander Brown
'''

import turtle

def makeTurtle():
    turtle.setup(450, 450)
    wn = turtle.Screen()
    wn.bgcolor('White')
    wn.title('HW 05 - Gold-Pressed Latinum')
    
    myTur = turtle.Turtle()
    myTur.pensize(3)
    myTur.speed(7)
    return myTur

def main():
    tur = makeTurtle()
    oneBar = float(1587.00)
    numOfBars = turtle.textinput("Number of Bars", "How many bars of Golf-Pressed Latinum")
    
    #convert user input into float
    numOfBarsFloat = float(numOfBars)
    
    #take the price of one bar and multiply by the amount user enters
    unformatedAmount = oneBar * numOfBarsFloat
    
    # format in dollars
    dollarAmount = f"${unformatedAmount:.2f}"
    
    tur.write(f'Value is {dollarAmount}')
    tur.hideturtle()
    turtle.done()

main()