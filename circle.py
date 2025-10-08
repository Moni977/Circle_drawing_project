#Name: Monireh Khoormak
#Discription: This program ask some information from user to creat a circle on a
# canvas of a window and calculates the circumference and area of that circle

from ezgraphics import GraphicsWindow
import math

#User input
#try:
widthSize = int(input("Width: "))
heightSize = int(input("Height: "))
radius = int(input("Radius: "))
outlineColor = input("Outline Color: ")
fillColorOfCircle = input("Fill Color of Circle: ")
user_name = input("Username: ")

#Creat graphic window and canvas inside it
win = GraphicsWindow(widthSize, heightSize)
canvas = win.canvas()
canvas.setBackground(0, 255, 224) #set background to light greenish blue
canvas.setLineWidth(5)

#Draw circle in the center
centerWidth = widthSize // 2
centerHeight= heightSize // 2
canvas.setOutline(outlineColor)
canvas.setFill(fillColorOfCircle)
circumference = round(radius * 2 * math.pi, 2)
area =  round(radius ** 2 * math.pi, 2)
canvas.drawOval(centerWidth - radius, centerHeight - radius, radius * 2, radius * 2)

textCenterWidth = 0.02 * heightSize
textCenterHeight= 0.02 * heightSize



message = user_name + "\nThe circumference: " + str(circumference) + "\nThe area: " + str(area)
canvas.drawText( textCenterWidth ,  textCenterHeight, message)

win.wait()


