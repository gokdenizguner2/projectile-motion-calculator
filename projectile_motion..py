import math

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
    x, y = position_at_time(v0, angle, y0, t)
    vx, vy = velocity_at_time(v0, angle, t)

    print(f"Position at t={t}s: ({x:.2f}, {y:.2f}) m")
    print(f"Velocity at t={t}s: ({vx:.2f}, {vy:.2f}) m/s")
else:
    print("Error: Time is outside the flight duration.")
