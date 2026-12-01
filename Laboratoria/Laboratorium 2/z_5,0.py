import math
import sys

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

def read_depth():
    while True:
        value = read_number('Glebokosc rekurencji (0-8): ')
        if value.is_integer() and 0 <= value <= 8:
            return int(value)
        print('Podaj liczbe calkowita od 0 do 8.')


# Wyznacza środka odcinka
def midpoint(a, b):
    return ((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0)


def draw_sierpinski_triangle(a, b, c, depth):
    if depth == 0:
        glBegin(GL_TRIANGLES)
        for vertex in (a, b, c):
            glVertex2f(*vertex)
        glEnd()
        return

    ab = midpoint(a, b)
    bc = midpoint(b, c)
    ca = midpoint(c, a)

    draw_sierpinski_triangle(a, ab, ca, depth - 1)
    draw_sierpinski_triangle(ab, b, bc, depth - 1)
    draw_sierpinski_triangle(ca, bc, c, depth - 1)

def render(vertices, depth):
    glClear(GL_COLOR_BUFFER_BIT)
    glColor3f(1.0, 0.0, 0.0)
    draw_sierpinski_triangle(*vertices, depth)
    glFlush()

def update_viewport(window, width, height):
    width = max(width, 1)
    height = max(height, 1)
    aspect_ratio = width / height

    glViewport(0, 0, width, height)
    glMatrixMode(GL_PROJECTION)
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
    print('Punkt (x, y) to lewy dolny wierzcholek trojkata rownobocznego.')
    print('Poczatkowy widoczny zakres osi X i Y: od -100 do 100.')

    # Dane
    try:
        x = read_number('x - polozenie w poziomie: ')
        y = read_number('y - polozenie w pionie: ')
        side = read_number('Dlugosc boku: ', positive=True)
        print('Poziom 0 to pelny trojkat; kazdy kolejny dodaje wyciecia.')
        depth = read_depth()
    except (EOFError, KeyboardInterrupt):
        print('\nAnulowano wprowadzanie danych.')
        return

    vertices = (
        (x, y),
        (x + side, y),
        (x + side / 2.0, y + side * math.sqrt(3.0) / 2.0)
    )

    # GLFW wyświetlenie
    if not glfwInit():
        sys.exit(-1)

    try:
        window = glfwCreateWindow(600, 600, 'Trojkat Sierpinskiego - 5.0', None, None)
        if not window:
            sys.exit(-1)

        glfwMakeContextCurrent(window)
        glfwSetFramebufferSizeCallback(window, update_viewport)
        glfwSwapInterval(1)
        update_viewport(window, *glfwGetFramebufferSize(window))
        glClearColor(1.0, 1.0, 1.0, 1.0)

        while not glfwWindowShouldClose(window):
            render(vertices, depth)
            glfwSwapBuffers(window)
            glfwWaitEvents()
    finally:
        glfwTerminate()


if __name__ == '__main__':
    main()
