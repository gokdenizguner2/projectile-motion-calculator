import math
import matplotlib.pyplot as plt

# Constants
g = 9.81  # Gravitational acceleration, m/s^2
x0 = 0  # Initial horizontal position, m
yf = 0  # Final vertical position, m

# Inputs
try:
    v0 = float(input("Initial velocity (m/s): "))
    angle = float(input("Launch angle (degrees): "))
    y0 = float(input("Initial height (m): "))
except ValueError:
    print("Error: Please enter valid numbers.")
    exit()

# Input validation
if (
    not all(math.isfinite(value) for value in (v0, angle, y0))
    or angle < -90
    or angle > 90
    or v0 < 0
    or y0 < 0
):
    print("Error: Invalid initial conditions.")
    exit()


# Calculations

def calculate_velocity_components(v0, angle):
    # Initial horizontal velocity, m/s
    if angle == 90 or angle == -90:
        v0x = 0
    else:
        v0x = v0 * math.cos(math.radians(angle))
    v0y = v0 * math.sin(math.radians(angle))  # Initial vertical velocity, m/s

    return v0x, v0y


def calculate_acceleration_components():
    ax = 0  # Horizontal acceleration, m/s^2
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

    t_flight = t_ascent + t_descent  # Total flight time, s
    horizontal_range = v0x * t_flight  # Horizontal range, m

    return t_ascent, t_descent, t_flight, y_max, horizontal_range


def calculate_final_velocity(v0, angle, t_flight):
    v0x, v0y = calculate_velocity_components(v0, angle)
    ax, ay = calculate_acceleration_components()

    vx_final = v0x
    vy_final = v0y + ay * t_flight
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


# Main program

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

print("--- Position and Velocity at Specific Time ---")

try:
    t = float(input("Time (s): "))
except ValueError:
    print("Error: Please enter a valid number.")
    exit()

# Time validation
if math.isfinite(t) and 0 <= t <= t_flight:
    x_at_t, y_at_t = position_at_time(v0, angle, y0, t)
    vx_at_t, vy_at_t = velocity_at_time(v0, angle, t)

    print(f"Position at t={t}s: ({x_at_t:.2f}, {y_at_t:.2f}) m")
    print(f"Velocity at t={t}s: ({vx_at_t:.2f}, {vy_at_t:.2f}) m/s")
else:
    print("Error: Time is outside the flight duration.")

# Plotting

x_points = []
y_points = []
vx_points = []
vy_points = []
v_points = []
ax_points = []
ay_points = []
time_points = []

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

fig, axes = plt.subplots(2, 2)
axes[0, 0].plot(x_points, y_points)
axes[0, 0].set_title("Projectile Motion Trajectory")
axes[0, 0].set_xlabel("Horizontal Distance (m)")
axes[0, 0].set_ylabel("Height (m)")

axes[0, 1].plot(time_points, vx_points, label="Vx")
axes[0, 1].plot(time_points, vy_points, label="Vy")
axes[0, 1].plot(time_points, v_points, label="V")
axes[0, 1].set_title("Velocity vs Time")
axes[0, 1].set_xlabel("Time (s)")
axes[0, 1].set_ylabel("Velocity (m/s)")
axes[0, 1].legend()

axes[1, 0].plot(time_points, ax_points, label="ax")
axes[1, 0].plot(time_points, ay_points, label="ay")
axes[1, 0].set_title("Acceleration vs Time")
axes[1, 0].set_xlabel("Time (s)")
axes[1, 0].set_ylabel("Acceleration (m/s^2)")
axes[1, 0].legend()

axes[1, 1].text(
    0.05, 0.9, f"Time to reach maximum height: {t_ascent:.2f} s", fontsize=10)
axes[1, 1].text(0.05, 0.8, f"Time to descend: {t_descent:.2f} s", fontsize=10)
axes[1, 1].text(0.05, 0.7, f"Total flight time: {t_flight:.2f} s", fontsize=10)
axes[1, 1].text(0.05, 0.6, f"Maximum height: {y_max:.2f} m", fontsize=10)
axes[1, 1].text(0.05, 0.5, f"Range: {horizontal_range:.2f} m", fontsize=10)
axes[1, 1].text(
    0.05, 0.4, f"Final speed: {calculate_final_velocity(v0, angle, t_flight):.2f} m/s", fontsize=10)

if math.isfinite(t) and 0 <= t <= t_flight:
    axes[1, 1].text(
        0.05, 0.3, f"Position at t={t:.2f}s: ({x_at_t:.2f}, {y_at_t:.2f}) m", fontsize=10)
    axes[1, 1].text(
        0.05, 0.2, f"Velocity at t={t:.2f}s: ({vx_at_t:.2f}, {vy_at_t:.2f}) m/s", fontsize=10)
else:
    axes[1, 1].text(
        0.05, 0.3, "Position at t: N/A", fontsize=10)
    axes[1, 1].text(
        0.05, 0.2, "Velocity at t: N/A", fontsize=10)

axes[1, 1].axis("off")
axes[1, 1].set_title("Summary")


fig.tight_layout()
plt.show()
