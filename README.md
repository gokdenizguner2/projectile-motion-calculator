
# Projectile Motion Calculator

## Overview

A Python program that calculates the motion of a projectile under constant gravitational acceleration.

The program uses classical kinematic equations to calculate the trajectory-related properties of a projectile in two-dimensional motion.

## Features

- Time to reach maximum height
- Descent time
- Total flight time
- Maximum height
- Horizontal range
- Final speed
- Position and velocity components at a specified time

## Mathematical Model

### Assumptions

- The projectile is treated as a point mass.
- Air resistance is neglected.
- Gravitational acceleration is constant at 9.81 m/s².
- Motion takes place in two dimensions.
- Horizontal acceleration is zero.
- The initial horizontal position is x = 0.
- The projectile lands at ground level (y = 0).

### Equations

The variables used in the equations are:

- `v0`: Initial speed (m/s)
- `θ`: Launch angle (degrees)
- `x0`: Initial horizontal position (m)
- `y0`: Initial vertical position (m)
- `g`: Gravitational acceleration (m/s²)
- `t`: Time (s)

The positive x-axis points horizontally in the direction of launch, and the positive y-axis points upward.

#### Initial Velocity Components

The initial velocity is resolved into horizontal and vertical components.

$$
v_{0x} = v_0 \cos(\theta)
$$

$$
v_{0y} = v_0 \sin(\theta)
$$

#### Position Equations

The projectile's position at time $t$ is calculated using:

$$
x(t) = x_0 + v_{0x}t
$$

$$
y(t) = y_0 + v_{0y}t - \frac{1}{2}gt^2
$$

#### Velocity Equations

The velocity components at time $t$ are:

$$
v_x(t) = v_{0x}
$$

$$
v_y(t) = v_{0y} - gt
$$

#### Flight Time

Time to reach maximum height:

$$
t_{ascent} = \frac{v_{0y}}{g}
$$

Maximum height:

$$
y_{max} = y_0 + \frac{v_{0y}^2}{2g}
$$

Time to descend from maximum height to ground level:

$$
t_{descent} = \sqrt{\frac{2y_{max}}{g}}
$$

Total flight time:

$$
t_{flight} = t_{ascent} + t_{descent}
$$

#### Horizontal Range

$$
R = v_{0x}t_{flight}
$$

#### Final Speed

$$
v_{final} = \sqrt{v_{x,final}^2 + v_{y,final}^2}
$$

where:

$$
v_{x,final} = v_{0x}
$$

$$
v_{y,final} = v_{0y} - gt_{flight}
$$

The final speed represents the magnitude of the projectile's velocity at impact.

## Installation and Usage

### Requirements

- Python 3.6 or later ([Download Python](https://www.python.org/downloads/))
- No external libraries required

The program was tested using Python 3.13.7.

### Running the Program

1. Download the `projectile_motion.py` file.
2. Open a terminal in the project directory.
3. Run the following command:

```bash
python projectile_motion.py
```

4. Enter the initial speed, launch angle, and initial height.
5. Enter a time value within the flight duration to calculate the position and velocity at that moment.

### Example Usage

Example inputs:

- Initial speed: 10 m/s
- Launch angle: 45 degrees
- Initial height: 0 m
- Time: 0.5 s

Example output:

```text
Initial velocity (m/s): 10
Launch angle (degrees): 45
Initial height (m): 0
--- Projectile Motion Results ---
Time to reach maximum height: 0.72 s
Time to descend: 0.72 s
Total flight time: 1.44 s
Maximum height: 2.55 m
Range: 10.19 m
Final velocity: 10.00 m/s
--- Position and Velocity at Specific Time ---
Time (s): 0.5
Position at t=0.5s: (3.54, 2.31) m
Velocity at t=0.5s: (7.07, 2.17) m/s
```

## Testing and Validation

The program was manually tested using five different projectile motion scenarios.

| Test | Initial Speed (m/s) | Angle (°) | Initial Height (m) | Flight Time (s) | Range (m) |
|------|---------------------|-----------|--------------------|-----------------|-----------|
| Standard projectile | 10 | 45 | 0 | 1.44 | 10.19 |
| Horizontal launch | 10 | 0 | 10 | 1.43 | 14.28 |
| Vertical launch | 10 | 90 | 0 | 2.04 | 0.00 |
| Free fall | 0 | 45 | 10 | 1.43 | 0.00 |
| Elevated launch | 20 | 30 | 5 | 2.45 | 42.51 |

All five test cases produced results consistent with the analytical equations of projectile motion, within the displayed rounding precision.

The tests cover standard projectile motion, horizontal and vertical launches, free fall, and launches from an elevated position.

These tests do not guarantee correct behavior for every possible numerical input.

## Limitations and Future Development

### Current Limitations

- Air resistance is not considered.
- Gravitational acceleration is assumed to be constant.
- Launch angles are restricted to 0–90 degrees.
- Initial speed and initial height cannot be negative.
- The projectile always lands at ground level (y = 0).
- The program provides numerical results only, without graphical visualization or animation.
- Extremely large numerical inputs may cause calculation errors.
- When both initial speed and initial height are zero, the total flight time is zero, so only t = 0 is accepted.

### Planned Improvements

- Support for negative launch angles (downward launches).
- Graphical visualization of the projectile trajectory.
- Animation of projectile motion.

These improvements are planned for future versions of the project.
