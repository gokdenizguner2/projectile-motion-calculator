import time

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

finished = False
start_time = None

fig, ax = plt.subplots()

point, = ax.plot([0], [0], "ro")
tail, = ax.plot([], [], "b-")
timer = ax.text(0.05, 0.95, "", transform=ax.transAxes)

x_history = []
y_history = []

fps = 50
dt = 1 / fps

v0 = 0
theta = np.radians(60)
g = 9.81

vx = v0 * np.cos(theta)
vy = v0 * np.sin(theta)

duration = (2 * vy) / g
R = vx * duration
H = (vy**2) / (2 * g)

ax.set_xlim(0, R * 1.1)
ax.set_ylim(0, H * 1.1)


def init():
    if finished:
        ani.event_source.stop()
        return point, tail, timer

    point.set_data([0], [0])
    tail.set_data([], [])
    timer.set_text("Time: 0.00 s")

    return point, tail, timer


def update(frame):
    global start_time, finished

    if finished:
        ani.event_source.stop()
        return point, tail, timer

    if start_time is None:
        start_time = time.perf_counter()

    elapsed_time = time.perf_counter() - start_time

    timer.set_text(f"Time: {elapsed_time:.2f} s")

    t = elapsed_time

    if t > duration:
        t = duration

    x = vx * t
    y = vy * t - 0.5 * g * t**2

    x_history.append(x)
    y_history.append(y)

    point.set_data([x], [y])
    tail.set_data(x_history, y_history)

    if t >= duration:
        finished = True
        ani.event_source.stop()

    return point, tail, timer


ani = FuncAnimation(
    fig,
    update,
    init_func=init,
    frames=None,
    interval=1000 * dt,
    repeat=False,
    blit=True,
    cache_frame_data=False,
)

plt.show()
