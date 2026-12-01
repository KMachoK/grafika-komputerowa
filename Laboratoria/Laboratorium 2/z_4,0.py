import sys
import math
import random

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
def draw_rectangle(x, y, a, b, d=0.0):
    # zniekształcenie d
    a *= random.uniform(1.0 - d, 1.0 + d)
    b *= random.uniform(1.0 - d, 1.0 + d)

    vertices = [(x, y), (x + a, y), (x + a, y + b), (x, y + b)]
    colors = [(random.random(), random.random(), random.random())
              for _ in range(4)]

    glBegin(GL_TRIANGLES)
    for index in (0, 1, 2, 0, 2, 3):
        glColor3f(*colors[index])
        glVertex2f(*vertices[index])
    glEnd()

def render(x, y, a, b, d, seed):
    glClear(GL_COLOR_BUFFER_BIT)
    random.seed(seed)
    draw_rectangle(x, y, a, b, d)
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
        print('Deformacja d: 0 = brak, 0.2 = zmiana bokow do 20%.')
        while True:
            d = read_number('d - stopien deformacji (0 <= d < 1): ')
            if 0.0 <= d < 1.0:
                break
            print('Podaj wartosc od 0 (wlacznie) do 1 (bez 1).')
    except (EOFError, KeyboardInterrupt):
        print('\nAnulowano wprowadzanie danych.')
        return
    seed = random.randrange(2**32)

    # GLFW wyświetlenie
    if not glfwInit():
        sys.exit(-1)
    try:
        window = glfwCreateWindow(400, 400, 'Deformacja prostokata - 4.0', None, None)
        if not window:
            sys.exit(-1)
        glfwMakeContextCurrent(window)
        glfwSetFramebufferSizeCallback(window, update_viewport)
        update_viewport(window, *glfwGetFramebufferSize(window))
        glfwSwapInterval(1)
        glClearColor(1.0, 1.0, 1.0, 1.0)
        while not glfwWindowShouldClose(window):
            render(x, y, a, b, d, seed)
            glfwSwapBuffers(window)
            glfwWaitEvents()
    finally:
        glfwTerminate()


if __name__ == '__main__':
    main()
