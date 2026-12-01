import sys

from glfw.GLFW import *
from OpenGL.GL import *


# Rysowanie
def draw_triangle():
    glBegin(GL_TRIANGLES)

    glColor3f(1.0, 0.0, 0.0)
    glVertex2f(-50.0, -50.0)

    glColor3f(0.0, 1.0, 0.0)
    glVertex2f(50.0, -50.0)

    glColor3f(0.0, 0.0, 1.0)
    glVertex2f(0.0, 50.0)

    glEnd()

def render():
    glClear(GL_COLOR_BUFFER_BIT)
    draw_triangle()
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
    # GLFW wyświetlenie
    if not glfwInit():
        sys.exit(-1)
    try:
        window = glfwCreateWindow(400, 400, 'Trojkat RGB - 3.0', None, None)
        if not window:
            sys.exit(-1)
        glfwMakeContextCurrent(window)
        glfwSetFramebufferSizeCallback(window, update_viewport)
        update_viewport(window, *glfwGetFramebufferSize(window))
        glfwSwapInterval(1)
        glClearColor(1.0, 1.0, 1.0, 1.0)
        while not glfwWindowShouldClose(window):
            render()
            glfwSwapBuffers(window)
            glfwWaitEvents()
    finally:
        glfwTerminate()


if __name__ == '__main__':
    main()
