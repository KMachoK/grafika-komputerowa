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

def read_integer(prompt, minimum, maximum):
    while True:
        value = read_number(prompt)
        if value.is_integer() and minimum <= value <= maximum:
            return int(value)
        print(f'Podaj liczbe calkowita od {minimum} do {maximum}.')

def draw_rectangle(x, y, a, b):
    vertices = [(x, y), (x + a, y), (x + a, y + b), (x, y + b)]

    glBegin(GL_TRIANGLES)
    for index in (0, 1, 2, 0, 2, 3):
        glVertex2f(*vertices[index])
    glEnd()


def draw_sierpinski_carpet(x, y, a, b, depth):
    if depth == 0:
        draw_rectangle(x, y, a, b)
        return

    # Siatkę 3 × 3
    small_a = a / 3.0
    small_b = b / 3.0
    for row in range(3):
        for column in range(3):
            if row == 1 and column == 1:
                continue
            draw_sierpinski_carpet(
                x + column * small_a, y + row * small_b,
                small_a, small_b, depth - 1
            )

def render(x, y, a, b, depth):
    glClear(GL_COLOR_BUFFER_BIT)
    glColor3f(1.0, 0.0, 0.0)
    draw_sierpinski_carpet(x, y, a, b, depth)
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
        depth = read_integer('Glebokosc rekurencji (0-5): ', 0, 5)
    except (EOFError, KeyboardInterrupt):
        print('\nAnulowano wprowadzanie danych.')
        return

    # GLFW wyświetlanie
    if not glfwInit():
        sys.exit(-1)
    try:
        window = glfwCreateWindow(400, 400, 'Dywan Sierpinskiego - 4.5', None, None)
        if not window:
            sys.exit(-1)
        glfwMakeContextCurrent(window)
        glfwSetFramebufferSizeCallback(window, update_viewport)
        update_viewport(window, *glfwGetFramebufferSize(window))
        glfwSwapInterval(1)
        glClearColor(1.0, 1.0, 1.0, 1.0)
        while not glfwWindowShouldClose(window):
            render(x, y, a, b, depth)
            glfwSwapBuffers(window)
            glfwWaitEvents()
    finally:
        glfwTerminate()


if __name__ == '__main__':
    main()
