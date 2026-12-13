
# Projectile Motion Calculator

**Version 1.3.0**

## Overview

A Python program that calculates and simulates the motion of a projectile under constant gravitational acceleration.

The program uses classical kinematic equations to calculate the trajectory-related properties of a projectile in two-dimensional motion, including downward launches.

Version 1.2 introduced three static Matplotlib plots and a results summary in a single window.

Version 1.3.0 introduces real-time projectile motion animation, improved input validation, and enhanced handling of zero-flight conditions.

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
- Real-time projectile motion animation
- Dynamic trajectory visualization with a persistent trail
- Real-time flight timer
- Automatic animation termination at the end of the flight
- Input validation for initial conditions and requested time
- Visual handling of zero-flight conditions
- Automatic axis limit adjustment for vertical launches, free fall, and zero-flight conditions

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

## Visualization

### Static Plots

The program generates three static plots and a results summary in a single window:

- **Projectile Motion Trajectory:** Displays the vertical position of the projectile against its horizontal position.
- **Velocity vs Time:** Displays horizontal velocity, vertical velocity, and total speed throughout the flight.
- **Acceleration vs Time:** Displays horizontal and vertical acceleration throughout the flight.
- **Summary:** Displays flight statistics and position and velocity components at the requested time.

When the total flight time is zero, markers and a "No flight occurred" message are displayed on the plots.

### Real-Time Animation

Introduced in Version 1.3.0, the animation visualizes the projectile's motion using the same analytical equations as the calculation module.

The animation includes:

- A moving point representing the projectile.
- A persistent trajectory trail showing its previous positions.
- A timer displaying the elapsed flight time.
- Axis limits adjusted according to the calculated horizontal range and maximum height.
- Automatic termination of animation updates when the total flight time is reached.

The animation uses `time.perf_counter()` to determine the actual elapsed time rather than relying solely on the number of rendered frames.

The target animation update rate is 50 frames per second. Actual rendering performance may vary depending on the execution environment.

The animation starts after the static plot window is closed.

## Installation and Usage

### Requirements

- Python 3.13 (tested version) ([Download Python](https://www.python.org/downloads/))
- Matplotlib

The program was tested using Python 3.13.7.

### Running the Program

1. Download the `projectile_motion.py` file.
2. Open a terminal in the project directory.
3. Install Matplotlib and run the program:

```bash
python -m pip install matplotlib
python projectile_motion.py
```

4. Enter the initial speed, launch angle, and initial height.
5. Enter a time value within the flight duration to calculate the position and velocity at that moment.
6. Examine the static plots and results summary.
7. Close the static plot window to start the real-time animation.

The program first displays the calculated flight statistics in the terminal, followed by three static plots and a summary panel in a single window.

After the static plot window is closed, the real-time animation starts in a separate window.

The animation displays the projectile's current position, its trajectory trail, and the elapsed flight time. Animation updates automatically stop when the projectile reaches the end of its flight.

### Input Validation

The initial conditions must satisfy the following requirements:

- Initial speed must be a finite, non-negative number.
- Launch angle must be a finite number between −90° and 90°.
- Initial height must be a finite, non-negative number.

Invalid initial conditions terminate the program with an error message.

The requested time must be a finite number between zero and the total flight time, inclusive.

If the requested time is invalid or outside the flight duration, an error message is displayed, but the simulation continues. The summary panel displays `N/A` for position and velocity at the requested time.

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
|---|---:|---:|---:|---:|---:|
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

### Version 1.3.0

The integrated simulation was manually tested using 16 planned test scenarios, covering projectile motion calculations, static plots, real-time animation, input validation, boundary conditions, and regression testing.

#### Projectile Motion Tests

| Test | Initial Speed (m/s) | Angle (°) | Initial Height (m) | Query Time (s) | Flight Time (s) | Range (m) | Final Speed (m/s) | Result |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Standard projectile | 20 | 45 | 0 | 1 | 2.88 | 40.77 | 20.00 | Pass |
| Elevated launch | 20 | 45 | 10 | 1 | 3.47 | 49.08 | 24.42 | Pass |
| Horizontal launch | 20 | 0 | 10 | 1 | 1.43 | 28.56 | 24.42 | Pass |
| Downward launch | 20 | -30 | 10 | 0.5 | 0.74 | 12.73 | 24.42 | Pass |
| Vertical launch | 20 | 90 | 0 | 1 | 4.08 | 0.00 | 20.00 | Pass |
| Free fall | 0 | 0 | 20 | 1 | 2.02 | 0.00 | 19.81 | Pass |
| Zero-flight condition | 20 | 0 | 0 | 0 | 0.00 | 0.00 | 20.00 | Pass |

The calculated results, static plots, and animation behavior were manually checked.

Axis limit issues identified during vertical launch, free fall, and zero-flight testing were addressed by introducing alternative axis limits for zero horizontal range and zero maximum height.

Zero-flight plots were improved by adding markers and explanatory messages.

#### Input Validation Tests

| Test | Input | Expected Behavior | Result |
|---|---|---|---|
| Negative initial speed | -20 m/s | Reject initial conditions | Pass |
| Invalid launch angle | 100° | Reject initial conditions | Pass |
| Negative initial height | -10 m | Reject initial conditions | Pass |
| Non-numeric initial input | abc | Display an error and terminate | Pass |
| Non-finite initial input | NaN | Reject initial conditions | Pass |
| Time outside flight duration | 5 s | Display N/A and continue | Pass |
| Non-numeric time input | abc | Display N/A and continue | Pass |

#### Regression Tests

| Test | Expected Behavior | Result |
|---|---|---|
| Standard projectile with valid query time | Correct calculations, plots, summary, and animation | Pass |
| Standard projectile with out-of-range query time | Error message, N/A in summary, and continued simulation | Pass |

#### Test Summary

| Test Category | Passed | Total |
|---|---:|---:|
| Projectile motion tests | 7 | 7 |
| Input validation tests | 7 | 7 |
| Regression tests | 2 | 2 |
| **Total** | **16** | **16** |

All 16 planned test scenarios passed following the fixes introduced during development.

Additional retests were performed after resolving the issues identified during testing.

The final source code was subsequently reformatted to improve readability without changing its computational logic. The formatting-only revision was not separately executed.

These manual tests do not guarantee correct behavior for every possible numerical input or execution environment. Animation timing accuracy across different systems has not been independently benchmarked.

## Limitations and Future Development

### Current Limitations

- Air resistance is not considered.
- Gravitational acceleration is assumed to be constant.
- Launch angles are restricted to −90°–90°.
- Initial speed and initial height cannot be negative.
- The projectile always lands at ground level (y = 0).
- User inputs are entered through the terminal.
- Static plots and animation are displayed in separate windows.
- Animation playback smoothness may depend on system performance.
- Extremely large numerical inputs may cause calculation errors.
- When the projectile starts at ground level with a non-positive vertical velocity, the total flight time is zero, so only t = 0 is accepted.

### Planned Improvements

- Graphical user interface (GUI).
- Interactive input controls.
- Integration of calculations, plots, and animation into a unified graphical interface.
- Improved visualization and user experience.
