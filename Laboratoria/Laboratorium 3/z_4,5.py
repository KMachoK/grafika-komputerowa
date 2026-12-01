import sys
from math import cos, degrees, pi, sin
from random import Random

from glfw.GLFW import *
from OpenGL.GL import *


def update_viewport(window, width, height):
    width = max(width, 1)
    height = max(height, 1)
    aspect = width / height
    horizontal = 7.5 * max(aspect, 1.0)
    vertical = 7.5 * max(1.0 / aspect, 1.0)

    glViewport(0, 0, width, height)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(-horizontal, horizontal, -vertical, vertical, -15.0, 15.0)
    glMatrixMode(GL_MODELVIEW)


def startup(window):
    update_viewport(window, *glfwGetFramebufferSize(window))
    glClearColor(0.03, 0.04, 0.07, 1.0)
    glEnable(GL_DEPTH_TEST)


def axes():
    glBegin(GL_LINES)
    glColor3f(1.0, 0.3, 0.3)
    glVertex3f(-5.0, 0.0, 0.0)
    glVertex3f(5.0, 0.0, 0.0)

    glColor3f(0.3, 1.0, 0.3)
    glVertex3f(0.0, -5.0, 0.0)
    glVertex3f(0.0, 5.0, 0.0)

    glColor3f(0.35, 0.55, 1.0)
    glVertex3f(0.0, 0.0, -5.0)
    glVertex3f(0.0, 0.0, 5.0)
    glEnd()


N = 41


def build_egg(size):
    parameters = [index / (size - 1) for index in range(size)]
    vertices = []

    for u in parameters:
        radius = -90 * u**5 + 225 * u**4 - 270 * u**3 + 180 * u**2 - 45 * u
        height = 160 * u**4 - 320 * u**3 + 160 * u**2 - 5
        row = [
            (radius * cos(pi * v), height, radius * sin(pi * v))
            for v in parameters
        ]
        vertices.append(row)

    return vertices


def build_colors(size):
    random = Random(3)
    colors = [
        [tuple(random.uniform(0.2, 1.0) for _ in range(3)) for _ in range(size)]
        for _ in range(size)
    ]

    # Brzegi v=0 i v=1 spotykają się przy odwróconym indeksie u.
    for i in range(size):
        colors[i][-1] = colors[size - 1 - i][0]

    # Wszystkie próbki każdego bieguna mają wspólne położenie.
    colors[0] = [colors[0][0]] * size
    colors[-1] = [colors[0][0]] * size
    middle = size // 2
    colors[middle] = [colors[middle][0]] * size

    return colors


def spin(angle):
    glRotatef(angle, 1.0, 0.0, 0.0)
    glRotatef(angle, 0.0, 1.0, 0.0)
    glRotatef(angle, 0.0, 0.0, 1.0)


def draw_egg(vertices, colors):
    size = len(vertices)

    for i in range(size - 1):
        glBegin(GL_TRIANGLE_STRIP)
        for j in range(size):
            # Naprzemiennie podajemy wierzchołki dwóch sąsiednich wierszy.
            glColor3f(*colors[i][j])
            glVertex3f(*vertices[i][j])
            glColor3f(*colors[i + 1][j])
            glVertex3f(*vertices[i + 1][j])
        glEnd()


def render(time, vertices, colors):
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    axes()
    spin(degrees(time))
    draw_egg(vertices, colors)


def main():
    if not glfwInit():
        sys.exit("Nie udało się uruchomić GLFW.")

    try:
        window = glfwCreateWindow(700, 700, "Lab 3 | 4,5 | Paski trojkatow", None, None)
        if not window:
            sys.exit("Nie udało się utworzyć okna OpenGL.")

        glfwMakeContextCurrent(window)
        glfwSetFramebufferSizeCallback(window, update_viewport)
        glfwSwapInterval(1)
        startup(window)

        vertices = build_egg(N)
        colors = build_colors(N)

        while not glfwWindowShouldClose(window):
            render(glfwGetTime(), vertices, colors)
            glfwSwapBuffers(window)
            glfwPollEvents()
    finally:
        glfwTerminate()


if __name__ == "__main__":
    main()
