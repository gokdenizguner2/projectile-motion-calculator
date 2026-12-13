# =============================================================================
# PROJECTILE MOTION SIMULATOR
# Version: 1.3.0
# Release Date: December 13, 2026
#
# A two-dimensional projectile motion simulator featuring analytical
# calculations, static graphs, real-time animation, and input validation.
# =============================================================================

import math
import time

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


# =============================================================================
# 1. CONSTANTS
# =============================================================================

g = 9.81  # Gravitational acceleration, m/s^2
x0 = 0    # Initial horizontal position, m
yf = 0    # Final vertical position, m


# =============================================================================
# 2. USER INPUTS
# =============================================================================

try:
    v0 = float(input("Initial velocity (m/s): "))
    angle = float(input("Launch angle (degrees): "))
    y0 = float(input("Initial height (m): "))
except ValueError:
    print("Error: Please enter valid numbers.")
    exit()

# Initial condition validation

if (
    not all(math.isfinite(value) for value in (v0, angle, y0))
    or angle < -90
    or angle > 90
    or v0 < 0
    or y0 < 0
):
    print("Error: Invalid initial conditions.")
    exit()


# =============================================================================
# 3. PHYSICS CALCULATIONS
# =============================================================================

def calculate_velocity_components(v0, angle):
    # Initial horizontal velocity, m/s
    if angle == 90 or angle == -90:
        v0x = 0
    else:
        v0x = v0 * math.cos(math.radians(angle))

    # Initial vertical velocity, m/s
    v0y = v0 * math.sin(math.radians(angle))

    return v0x, v0y


def calculate_acceleration_components():
    ax = 0   # Horizontal acceleration, m/s^2
    ay = -g  # Vertical acceleration, m/s^2

    return ax, ay


def calculate_time_and_distance(v0, angle, y0):
    v0x, v0y = calculate_velocity_components(v0, angle)

    if v0y < 0:
        # Downward projectile motion
        t_ascent = 0
        y_max = y0

        t_descent = (
            v0y + math.sqrt(v0y**2 + 2 * g * (y0 - yf))
        ) / g
    else:
        # Upward projectile motion, horizontal throw, and free fall
        t_ascent = v0y / g
        y_max = y0 + v0y**2 / (2 * g)
        t_descent = math.sqrt(2 * (y_max - yf) / g)

    t_flight = t_ascent + t_descent      # Total flight time, s
    horizontal_range = v0x * t_flight   # Horizontal range, m

    return t_ascent, t_descent, t_flight, y_max, horizontal_range


def calculate_final_velocity(v0, angle, t_flight):
    v0x, v0y = calculate_velocity_components(v0, angle)
    ax, ay = calculate_acceleration_components()

    vx_final = v0x
    vy_final = v0y + ay * t_flight

    # Magnitude of the final velocity
    v_final = math.sqrt(vx_final**2 + vy_final**2)

    return v_final


def position_at_time(v0, angle, y0, t):
    v0x, v0y = calculate_velocity_components(v0, angle)
    ax, ay = calculate_acceleration_components()

    x = x0 + v0x * t + 0.5 * ax * t**2
    y = y0 + v0y * t + 0.5 * ay * t**2

    return x, y


def velocity_at_time(v0, angle, t):
    v0x, v0y = calculate_velocity_components(v0, angle)
    ax, ay = calculate_acceleration_components()

    vx = v0x + ax * t
    vy = v0y + ay * t

    return vx, vy


# =============================================================================
# 4. MAIN PROGRAM
# =============================================================================

# 4.1. General projectile motion results
t_ascent, t_descent, t_flight, y_max, horizontal_range = (
    calculate_time_and_distance(v0, angle, y0)
)

print("--- Projectile Motion Results ---")

print(f"Time to reach maximum height: {t_ascent:.2f} s")
print(f"Time to descend: {t_descent:.2f} s")
print(f"Total flight time: {t_flight:.2f} s")
print(f"Maximum height: {y_max:.2f} m")
print(f"Range: {horizontal_range:.2f} m")
print(
    f"Final velocity: {calculate_final_velocity(v0, angle, t_flight):.2f} m/s"
)

# 4.2. Position and velocity at a specific time
print("--- Position and Velocity at Specific Time ---")

try:
    t = float(input("Time (s): "))
except ValueError:
    t = float("nan")

# Validate the requested time without interrupting the simulation
if math.isfinite(t) and 0 <= t <= t_flight:
    x_at_t, y_at_t = position_at_time(v0, angle, y0, t)
    vx_at_t, vy_at_t = velocity_at_time(v0, angle, t)

    print(f"Position at t={t}s: ({x_at_t:.2f}, {y_at_t:.2f}) m")
    print(f"Velocity at t={t}s: ({vx_at_t:.2f}, {vy_at_t:.2f}) m/s")
elif math.isfinite(t):
    print("Error: Time is outside the flight duration.")
else:
    print("Error: Invalid time value.")


# =============================================================================
# 5. STATIC PLOTS
# =============================================================================

# 5.1. Data initialization
x_points = []
y_points = []

vx_points = []
vy_points = []
v_points = []

ax_points = []
ay_points = []

time_points = []

# 5.2. Data sampling
# Sample 101 points across the entire flight duration
for sample_time in range(0, 101):
    sample_time *= t_flight / 100

    x, y = position_at_time(v0, angle, y0, sample_time)
    x_points.append(x)
    y_points.append(y)

    vx, vy = velocity_at_time(v0, angle, sample_time)
    vx_points.append(vx)
    vy_points.append(vy)
    v_points.append(math.sqrt(vx**2 + vy**2))

    ax, ay = calculate_acceleration_components()
    ax_points.append(ax)
    ay_points.append(ay)

    time_points.append(sample_time)

# 5.3. Figure initialization
fig, axes = plt.subplots(2, 2)

# Display markers when no flight occurs
if t_flight == 0:
    plot_marker = "o"
else:
    plot_marker = None

# 5.4. Projectile motion trajectory
axes[0, 0].plot(x_points, y_points, marker=plot_marker)

axes[0, 0].set_title("Projectile Motion Trajectory")
axes[0, 0].set_xlabel("Horizontal Distance (m)")
axes[0, 0].set_ylabel("Height (m)")

# 5.5. Velocity vs time
axes[0, 1].plot(time_points, vx_points, label="Vx", marker=plot_marker)
axes[0, 1].plot(time_points, vy_points, label="Vy", marker=plot_marker)
axes[0, 1].plot(time_points, v_points, label="V", marker=plot_marker)

axes[0, 1].set_title("Velocity vs Time")
axes[0, 1].set_xlabel("Time (s)")
axes[0, 1].set_ylabel("Velocity (m/s)")
axes[0, 1].legend()

# 5.6. Acceleration vs time
axes[1, 0].plot(time_points, ax_points, label="ax", marker=plot_marker)
axes[1, 0].plot(time_points, ay_points, label="ay", marker=plot_marker)

axes[1, 0].set_title("Acceleration vs Time")
axes[1, 0].set_xlabel("Time (s)")
axes[1, 0].set_ylabel("Acceleration (m/s^2)")
axes[1, 0].legend()

# 5.7. Summary panel
axes[1, 1].text(
    0.05, 0.9,
    f"Time to reach maximum height: {t_ascent:.2f} s",
    fontsize=10
)

axes[1, 1].text(0.05, 0.8, f"Time to descend: {t_descent:.2f} s", fontsize=10)

axes[1, 1].text(0.05, 0.7, f"Total flight time: {t_flight:.2f} s", fontsize=10)

axes[1, 1].text(0.05, 0.6, f"Maximum height: {y_max:.2f} m", fontsize=10)

axes[1, 1].text(0.05, 0.5, f"Range: {horizontal_range:.2f} m", fontsize=10)

axes[1, 1].text(
    0.05, 0.4,
    f"Final speed: {calculate_final_velocity(v0, angle, t_flight):.2f} m/s",
    fontsize=10
)

# Display time-specific results only when the requested time is valid
if math.isfinite(t) and 0 <= t <= t_flight:
    axes[1, 1].text(
        0.05, 0.3,
        f"Position at t={t:.2f}s: ({x_at_t:.2f}, {y_at_t:.2f}) m",
        fontsize=10
    )

    axes[1, 1].text(
        0.05, 0.2,
        f"Velocity at t={t:.2f}s: ({vx_at_t:.2f}, {vy_at_t:.2f}) m/s",
        fontsize=10
    )
else:
    axes[1, 1].text(0.05, 0.3, "Position at t: N/A", fontsize=10)

    axes[1, 1].text(0.05, 0.2, "Velocity at t: N/A", fontsize=10)

axes[1, 1].axis("off")
axes[1, 1].set_title("Summary")

# 5.8. Zero-flight condition
if t_flight == 0:
    axes[0, 0].text(
        0.05, 0.9,
        "No flight occurred",
        transform=axes[0, 0].transAxes,
        ha="left"
    )

    axes[0, 1].text(
        0.05, 0.9,
        "No flight occurred",
        transform=axes[0, 1].transAxes,
        ha="left"
    )

    axes[1, 0].text(
        0.05, 0.9,
        "No flight occurred",
        transform=axes[1, 0].transAxes,
        ha="left"
    )

# 5.9. Display static plots
fig.tight_layout()
plt.show()


# =============================================================================
# 6. REAL-TIME ANIMATION
# =============================================================================

# 6.1. Animation initialization
finished = False
start_time = None

fig, ax = plt.subplots()

point, = ax.plot([x0], [y0], "ro")
tail, = ax.plot([], [], "b-")
timer = ax.text(0.05, 0.95, "", transform=ax.transAxes)

x_history = []
y_history = []

fps = 50
dt = 1 / fps

# 6.2. Axis limits
if horizontal_range == 0:
    ax.set_xlim(-1, 1)
else:
    ax.set_xlim(0, horizontal_range * 1.1)

if y_max == 0:
    ax.set_ylim(-1, 1)
else:
    ax.set_ylim(0, y_max * 1.1)

# 6.3. Animation initialization function
def init():
    # Prevent the animation from restarting after completion
    if finished:
        ani.event_source.stop()
        return point, tail, timer

    # Set the initial position, trajectory, and timer
    point.set_data([x0], [y0])
    tail.set_data([], [])
    timer.set_text("Time: 0.00 s")

    return point, tail, timer

# 6.4. Animation update function
def update(frame):
    global start_time, finished

    # Stop further updates after the flight is completed
    if finished:
        ani.event_source.stop()
        return point, tail, timer

    # Record the starting time on the first frame
    if start_time is None:
        start_time = time.perf_counter()

    # Calculate the actual elapsed time
    elapsed_time = time.perf_counter() - start_time

    t = elapsed_time

    # Prevent the simulation from exceeding the flight duration
    if t > t_flight:
        t = t_flight

    timer.set_text(f"Time: {t:.2f} s")

    x, y = position_at_time(v0, angle, y0, t)

    x_history.append(x)
    y_history.append(y)

    point.set_data([x], [y])
    tail.set_data(x_history, y_history)

    # Stop the animation at the end of the flight
    if t >= t_flight:
        finished = True
        ani.event_source.stop()

    return point, tail, timer

# 6.5. Create and display the animation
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
