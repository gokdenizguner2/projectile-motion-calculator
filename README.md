[README.md](https://github.com/user-attachments/files/35570514/README.md)
# Projectile Motion Calculator

**Version 1.2.1**

## Overview

A Python program that calculates the motion of a projectile under constant gravitational acceleration.

The program uses classical kinematic equations to calculate the trajectory-related properties of a projectile in two-dimensional motion, including downward launches.

Version 1.2 adds three static Matplotlib plots and a results summary in a single window.

## Features

Supported motion types include free fall, horizontal launches, upward and downward vertical launches, and upward and downward angled launches.

- Time to reach maximum height
- Descent time
- Total flight time
- Maximum height
- Horizontal range
- Final speed
- Position and velocity components at a specified time
- 2D trajectory plot showing height against horizontal distance
- Velocity plot showing horizontal and vertical components and speed over time
- Acceleration plot showing horizontal and vertical components over time
- Summary panel with flight statistics and the results at the requested time

## Mathematical Model

### Assumptions

- The projectile is treated as a point mass.
- Air resistance is neglected.
- Gravitational acceleration is constant at 9.81 m/s².
- Motion takes place in two dimensions.
- Horizontal acceleration is zero.
- The initial horizontal position is x = 0.
- The projectile lands at ground level (y = 0).
- Launch angles range from −90° to 90°, measured from the horizontal.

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

**Case 1: Non-negative initial vertical velocity ($v_{0y} \geq 0$)**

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

**Case 2: Negative initial vertical velocity ($v_{0y} < 0$)**

The projectile moves downward immediately, so there is no ascent phase.

$$
t_{ascent} = 0
$$

$$
y_{max} = y_0
$$

Solving the vertical position equation for the time at which the projectile reaches ground level gives:

$$
t_{descent} = \frac{v_{0y} + \sqrt{v_{0y}^2 + 2gy_0}}{g}
$$

**Both cases**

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

- Python 3.13 (tested version) ([Download Python](https://www.python.org/downloads/))
- Matplotlib

The program was tested using Python 3.13.7.

### Running the Program

1. Download the `projectile_motion..py` file.
2. Open a terminal in the project directory.
3. Install Matplotlib and run the program:

```bash
python -m pip install matplotlib
python projectile_motion..py
```

4. Enter the initial speed, launch angle, and initial height.
5. Enter a time value within the flight duration to calculate the position and velocity at that moment.

The program opens one window with the three plots and the summary. If the requested time is outside the flight duration, the plots still open and the summary displays `N/A` for position and velocity.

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

### Downward Launch Example

```text
Initial velocity (m/s): 20
Launch angle (degrees): -30
Initial height (m): 10
--- Projectile Motion Results ---
Time to reach maximum height: 0.00 s
Time to descend: 0.74 s
Total flight time: 0.74 s
Maximum height: 10.00 m
Range: 12.73 m
Final velocity: 24.42 m/s
--- Position and Velocity at Specific Time ---
Time (s): 0.4
Position at t=0.4s: (6.93, 5.22) m
Velocity at t=0.4s: (17.32, -13.92) m/s
```

## Testing and Validation

### Version 1.0

The initial version was manually tested using five different projectile motion scenarios.

| Test | Initial Speed (m/s) | Angle (°) | Initial Height (m) | Flight Time (s) | Range (m) |
|------|---------------------|-----------|--------------------|-----------------|-----------|
| Standard projectile | 10 | 45 | 0 | 1.44 | 10.19 |
| Horizontal launch | 10 | 0 | 10 | 1.43 | 14.28 |
| Vertical launch | 10 | 90 | 0 | 2.04 | 0.00 |
| Free fall | 0 | 45 | 10 | 1.43 | 0.00 |
| Elevated launch | 20 | 30 | 5 | 2.45 | 42.51 |

All five test cases produced results consistent with the analytical equations of projectile motion, within the displayed rounding precision.

The tests cover standard projectile motion, horizontal and vertical launches, free fall, and launches from an elevated position.

### Version 1.1

Eight manual tests were performed on the updated calculation logic, including downward launches, a boundary case, and regression tests of existing motion types.

| Test | Initial Speed (m/s) | Angle (°) | Initial Height (m) | Query Time (s) | Flight Time (s) | Range (m) | Final Speed (m/s) | Result |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Downward launch | 20 | -30 | 10 | 0.4 | 0.74 | 12.73 | 24.42 | Pass |
| Downward vertical launch | 10 | -90 | 10 | 0.4 | 0.74 | 0.00 | 17.21 | Pass |
| Downward launch | 10 | -45 | 10 | 0.4 | 0.88 | 6.21 | 17.21 | Pass |
| Ground-level downward launch | 10 | -45 | 0 | 0 | 0.00 | 0.00 | 10.00 | Pass |
| Horizontal launch | 10 | 0 | 10 | 0.7 | 1.43 | 14.28 | 17.21 | Pass |
| Standard projectile | 10 | 45 | 0 | 0.7 | 1.44 | 10.19 | 10.00 | Pass |
| Free fall | 0 | 0 | 10 | 0.7 | 1.43 | 0.00 | 14.01 | Pass |
| Upward vertical launch | 10 | 90 | 0 | 1 | 2.04 | 0.00 | 10.00 | Pass |

All eight tests passed, including checks of position and velocity components at the specified times. Subsequent formatting-only edits were not separately executed.

These tests do not guarantee correct behavior for every possible numerical input.

### Version 1.2

The plots and summary were manually checked with an initial speed of 19.62 m/s, a launch angle of 30°, and an initial height of 0 m.

| Requested time | Observed result |
|---|---|
| 1.00 s | The summary showed position (16.99, 4.90) m and velocity (16.99, approximately 0.00) m/s. |
| 5.00 s | The plots opened and the summary showed `N/A` for position and velocity. |

### Version 1.2.1

Fixed the trajectory plot for exactly +90° and −90° launches by setting the horizontal velocity component to zero. Both manual tests showed a vertical line at `x = 0` and a range of 0.00 m.

| Test | Initial Speed (m/s) | Angle (°) | Initial Height (m) | Flight Time (s) |
|---|---:|---:|---:|---:|
| Upward vertical launch | 10 | 90 | 0 | 2.04 |
| Downward vertical launch | 10 | −90 | 10 | 0.74 |

## Limitations and Future Development

### Current Limitations

- Air resistance is not considered.
- Gravitational acceleration is assumed to be constant.
- Launch angles are restricted to −90°–90°.
- Initial speed and initial height cannot be negative.
- The projectile always lands at ground level (y = 0).
- The plots are static.
- Extremely large numerical inputs may cause calculation errors.
- When the projectile starts at ground level with a non-positive vertical velocity, the total flight time is zero, so only t = 0 is accepted.

### Planned Improvements

- Animation of projectile motion.
