# Projectile Motion Animation Prototype

## Overview

A standalone animation prototype developed for the Projectile Motion Calculator project using Python, NumPy, and Matplotlib.

The prototype demonstrates real-time projectile motion based on classical kinematics.

## Features

- Time-based animation using `time.perf_counter()`.
- Real-time elapsed time display.
- Dynamic projectile position and trajectory visualization.
- Automatic animation termination upon landing.
- Protection against unintended animation restarts after window resizing.

## Testing

The prototype was manually tested under different conditions:

- Initial velocities
- Launch angles
- Target FPS settings
- Window resizing during and after animation
- Zero initial velocity

Vertical launch visualization will be handled during integration using the main application's existing logic.

## Usage

Run `animation_prototype.py` with Python. Simulation parameters can be modified directly in the source code.

## Development Status

The animation prototype has been developed and manually tested. Integration into the main application is pending.

This prototype is not part of the current stable release (v1.2.1).
