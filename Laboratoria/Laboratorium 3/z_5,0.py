import sys
from math import sqrt

from glfw.GLFW import *
from OpenGL.GL import *


INITIAL_LEVEL = 3
MAX_LEVEL = 5

# Współrzędne
EDGE = 6.0
HEIGHT = EDGE * sqrt(2.0 / 3.0)
BASE_RADIUS = EDGE / sqrt(3.0)
BASE_Y = -HEIGHT / 3.0
TETRAHEDRON = (
    (-EDGE / 2.0, BASE_Y, -BASE_RADIUS / 2.0),
    (EDGE / 2.0, BASE_Y, -BASE_RADIUS / 2.0),
    (0.0, BASE_Y, BASE_RADIUS),
    (0.0, BASE_Y + HEIGHT, 0.0),
)
FACES = ((0, 1, 2), (0, 3, 1), (1, 3, 2), (2, 3, 0))


def build_fractal(vertices, level):
    if level == 0:
        yield vertices
        return

    for anchor in vertices:
        child = tuple(
            tuple((coordinate + fixed) / 2 for coordinate, fixed in zip(point, anchor))
            for point in vertices
        )
        yield from build_fractal(child, level - 1)


def vertex_color(vertex):
    x, y, z = vertex
    return (
        0.28 + 0.65 * (x + EDGE / 2.0) / EDGE,
        0.30 + 0.65 * (y - BASE_Y) / HEIGHT,
        0.32 + 0.62 * (z + BASE_RADIUS / 2.0) / (1.5 * BASE_RADIUS),
    )


def build_triangles(level):
    triangles = []
    for tetrahedron in build_fractal(TETRAHEDRON, level):
        colored_vertices = [(vertex_color(point), point) for point in tetrahedron]
        for a, b, c in FACES:
            triangles.append((colored_vertices[a], colored_vertices[b], colored_vertices[c]))
    return triangles

def update_viewport(window, width, height):
    width, height = max(width, 1), max(height, 1)
    aspect = width / height
    horizontal = 5.5 * max(aspect, 1.0)
    vertical = 5.5 * max(1.0 / aspect, 1.0)

    glViewport(0, 0, width, height)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(-horizontal, horizontal, -vertical, vertical, -15.0, 15.0)
    glMatrixMode(GL_MODELVIEW)


def render(time, triangles):
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glRotatef(24.0, 1.0, 0.0, 0.0)
    glRotatef(time * 24.0, 0.0, 1.0, 0.0)
    glBegin(GL_TRIANGLES)
    for triangle in triangles:
        for color, vertex in triangle:
            glColor3f(*color)
            glVertex3f(*vertex)
    glEnd()


def main():
    if not glfwInit():
        sys.exit("Nie udało się uruchomić GLFW.")

    try:
        window = glfwCreateWindow(700, 700, "Lab 3", None, None)
        if not window:
            sys.exit("Nie udało się utworzyć okna OpenGL.")

        glfwMakeContextCurrent(window)
        glfwSetFramebufferSizeCallback(window, update_viewport)
        glfwSwapInterval(1)
        update_viewport(window, *glfwGetFramebufferSize(window))
        glClearColor(0.03, 0.04, 0.07, 1.0)
        glEnable(GL_DEPTH_TEST)
        glShadeModel(GL_SMOOTH)

        level = INITIAL_LEVEL
        triangles = build_triangles(level)

        def update_title():
            glfwSetWindowTitle(window, f"Lab 3 | Sierpinski 3D | Iteracje: {level} | UP / DOWN")

        def on_key(window, key, scancode, action, mods):
            nonlocal level, triangles
            if action != GLFW_PRESS:
                return
            if key == GLFW_KEY_ESCAPE:
                glfwSetWindowShouldClose(window, GLFW_TRUE)
                return

            step = {GLFW_KEY_UP: 1, GLFW_KEY_DOWN: -1}.get(key, 0)
            new_level = min(MAX_LEVEL, max(0, level + step))
            if new_level != level:
                level = new_level
                triangles = build_triangles(level)
                update_title()

        update_title()
        glfwSetKeyCallback(window, on_key)
        while not glfwWindowShouldClose(window):
            render(glfwGetTime(), triangles)
            glfwSwapBuffers(window)
            glfwPollEvents()
    finally:
        glfwTerminate()


if __name__ == "__main__":
    main()
