from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import time

W_Width, W_Height = 1000, 550
point_speed = 0.1
point_size = 10
all_points = []
stop_moving = False
blink_effect = False
latest_blink_time = 0
screen_is_visible = True

class Point_Generator:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.speed_at_x = random.choice([-1, 1]) * point_speed
        self.speed_at_y = random.choice([-1, 1]) * point_speed
        self.point_color = [random.random(), random.random(), random.random()]

def show_points():
    glPointSize(point_size)
    glBegin(GL_POINTS)
    for point in all_points:
        if screen_is_visible == True:
            glColor3f(*point.point_color)
            glVertex2f(point.x, point.y)
    glEnd()

def keyboardListener(key, x, y):
    global stop_moving
    if key == b' ':
        stop_moving = not stop_moving
    glutPostRedisplay()
    
def specialKeyboardListener(key, x, y):
    global point_speed
    if key == GLUT_KEY_UP:
        point_speed *= 2
    if key == GLUT_KEY_DOWN:
        point_speed /= 2
    for point in all_points:
        if point.speed_at_x != 0 or point.speed_at_y != 0:
            choice_for_x = random.choice([-1, 1])
            choice_for_y = random.choice([-1, 1])
            point.speed_at_x = point_speed * choice_for_x
            point.speed_at_y = point_speed * choice_for_y   
    glutPostRedisplay()
    
def mouseListener(button, state, x, y):
    global all_points, point_size, blink_effect, latest_blink_time
    if button == GLUT_RIGHT_BUTTON:
        if state == GLUT_DOWN:
            x_new, y_new = convert_coordinate(x, y)
            new_point = Point_Generator(x_new, y_new)
            all_points.append(new_point)
    elif button == GLUT_LEFT_BUTTON:
        if state == GLUT_DOWN:
            blink_effect = not blink_effect
            latest_blink_time = time.time()
    glutPostRedisplay()    
    
def show_points_with_movements():
    global stop_moving, blink_effect, latest_blink_time, screen_is_visible
    time_now = time.time()
    
    for point in all_points:
        if stop_moving == False:
            point.x += point.speed_at_x
            point.y += point.speed_at_y
            
            if point.x <= 0 or point.x >= W_Width:
                point.speed_at_x *= -1
            if point.y <= 0 or point.y >= W_Height:
                point.speed_at_y *= -1
    
    if blink_effect == True:
        if time_now - latest_blink_time >= 0.5:
            screen_is_visible = not screen_is_visible
            latest_blink_time = time_now

def convert_coordinate(x, y):
    return x, W_Height - y

def iterate():
    glViewport(0, 0, W_Width, W_Height)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0.0, W_Width, 0.0, W_Height, 0.0, 1.0)
    glMatrixMode (GL_MODELVIEW)
    glLoadIdentity()
    
def showScreen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glClearColor(0,0,0,0)
    glLoadIdentity()
    iterate()
    show_points_with_movements()
    if screen_is_visible == True or blink_effect == False:
        show_points()
    glutSwapBuffers()    


glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGBA | GLUT_DEPTH)
glutInitWindowSize(W_Width, W_Height)
glutInitWindowPosition(0, 0)
wind = glutCreateWindow(b"The Amazing Box")
glutDisplayFunc(showScreen)
glutIdleFunc(showScreen)
glutKeyboardFunc(keyboardListener)
glutSpecialFunc(specialKeyboardListener)
glutMouseFunc(mouseListener)

glutMainLoop()