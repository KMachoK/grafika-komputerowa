import sys
import math

from glfw.GLFW import *
from OpenGL.GL import *

def read_number(prompt, positive=False):
    while True:
        try:
            value = float(input(prompt).replace(',', '.'))
        except ValueError:
            print('Podaj poprawna liczbe.')
            continue

        if not math.isfinite(value):
            print('Podaj skonczona liczbe.')
        elif positive and value <= 0:
            print('Dlugosc boku musi byc wieksza od zera.')
        else:
            return value

# Rysowanie
def draw_rectangle(x, y, a, b):
    glColor3f(1.0, 1.0, 0.0)
    glBegin(GL_TRIANGLES)
    glVertex2f(x, y)
    glVertex2f(x + a, y)
    glVertex2f(x + a, y + b)
    glVertex2f(x, y)
    glVertex2f(x + a, y + b)
    glVertex2f(x, y + b)
    glEnd()

def render(x, y, a, b):
    glClear(GL_COLOR_BUFFER_BIT)
    draw_rectangle(x, y, a, b)
    glFlush()

def update_viewport(window, width, height):
    if width == 0:
        width = 1
    if height == 0:
        height = 1
    aspect_ratio = width / height

    glMatrixMode(GL_PROJECTION)
    glViewport(0, 0, width, height)
    glLoadIdentity()

    if width <= height:
        glOrtho(-100.0, 100.0, -100.0 / aspect_ratio, 100.0 / aspect_ratio,
                1.0, -1.0)
    else:
        glOrtho(-100.0 * aspect_ratio, 100.0 * aspect_ratio, -100.0, 100.0,
                1.0, -1.0)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()


def main():
    # Dane
    try:
        print('Punkt (x, y) to lewy dolny rog. Poczatkowy zakres osi: od -100 do 100.')
        x = read_number('x - polozenie w poziomie: ')
        y = read_number('y - polozenie w pionie: ')
        a = read_number('a - szerokosc: ', positive=True)
        b = read_number('b - wysokosc: ', positive=True)
    except (EOFError, KeyboardInterrupt):
        print('\nAnulowano wprowadzanie danych.')
        return

    # GLFW wyświetlenia
    if not glfwInit():
        sys.exit(-1)
    try:
        window = glfwCreateWindow(400, 400, 'Prostokat - 3.5', None, None)
        if not window:
            sys.exit(-1)
        glfwMakeContextCurrent(window)
        glfwSetFramebufferSizeCallback(window, update_viewport)
        update_viewport(window, *glfwGetFramebufferSize(window))
        glfwSwapInterval(1)
        glClearColor(1.0, 1.0, 1.0, 1.0)
        while not glfwWindowShouldClose(window):
            render(x, y, a, b)
            glfwSwapBuffers(window)
            glfwWaitEvents()
    finally:
        glfwTerminate()


if __name__ == '__main__':
    main()
