import sys
from math import cos, degrees, pi, sin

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


def spin(angle):
    glRotatef(angle, 1.0, 0.0, 0.0)
    glRotatef(angle, 0.0, 1.0, 0.0)
    glRotatef(angle, 0.0, 0.0, 1.0)


def draw_egg(vertices):
    size = len(vertices)

    glColor3f(0.38, 0.82, 1.0)
    glBegin(GL_LINES)
    for i in range(size):
        for j in range(size - 1):
            glVertex3f(*vertices[i][j])
            glVertex3f(*vertices[i][j + 1])

    for i in range(size - 1):
        for j in range(size):
            glVertex3f(*vertices[i][j])
            glVertex3f(*vertices[i + 1][j])
    glEnd()


def render(time, vertices):
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    axes()
    spin(degrees(time))
    draw_egg(vertices)


def main():
    if not glfwInit():
        sys.exit("Nie udało się uruchomić GLFW.")

    try:
        window = glfwCreateWindow(700, 700, "Lab 3 | 3,5 | Linie", None, None)
        if not window:
            sys.exit("Nie udało się utworzyć okna OpenGL.")

        glfwMakeContextCurrent(window)
        glfwSetFramebufferSizeCallback(window, update_viewport)
        glfwSwapInterval(1)
        startup(window)

        vertices = build_egg(N)

        while not glfwWindowShouldClose(window):
            render(glfwGetTime(), vertices)
            glfwSwapBuffers(window)
            glfwPollEvents()
    finally:
        glfwTerminate()


if __name__ == "__main__":
    main()
