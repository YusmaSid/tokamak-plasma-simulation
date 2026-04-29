## Simulating Charged Particle Confinement in Tokamak-like Magnetic Fields

### Background and Motivation
Plasma is a state of matter consisting of an ionized gas in which a significant fraction of the atoms are separated into free electrons and ions, typically occurring at high temperatures. Because of this ionization, plasma contains charged particles that react to electromagnetic fields. Tokamaks use magnetic fields to confine plasma to sustain controlled nuclear fusion reactions. 

This project simulates how charged particles move under different magnetic field configurations to better understand the principles of magnetic confinement and why tokamaks use toroidal fields.

### Installation
Clone the repository:
git clone https://github.com/YusmaSid/tokamak-plasma-simulation.git

cd tokamak-plasma-simulation

Install required dependencies: 
pip install numpy matplotlib scipy

### Usage

### Methods and Approach
The motion of a charged particle is modeled using the Lorentz force equation:
F = q (v × B)

This is rewritten as a system of first-order differential equations and solved numerically using `scipy.integrate.solve_ivp`.

#### Magnetic Field Model

To approximate tokamak behavior, a position-dependent magnetic field is used. The dominant component is a toroidal magnetic field that circulates around the central axis:

- The magnetic field strength scales as B ∝ 1/R, where R = √(x² + y²)
- The field direction follows the toroidal (azimuthal) direction around the device

This produces a magnetic field that is stronger near the inner radius and weaker further outward, mimicking key features of tokamak magnetic geometry.

#### Confinement Approximation

Because a purely toroidal field does not fully confine particles, an additional restoring force is introduced:

- A spring-like acceleration pulls the particle toward the torus centerline (major radius R₀)
- This mimics the stabilizing effects of more complex magnetic structures (e.g., poloidal fields) in real tokamaks

#### Numerical Setup

- Initial position is chosen near the torus (R ≈ R₀)
- The particle is given an initial velocity with both tangential and vertical components
- The system is integrated over time to track the particle trajectory in 3D space

#### Visualization

- A torus is rendered using parametric equations to represent the tokamak geometry
- The particle trajectory is animated in 3D
- Results are saved as GIFs for comparison between different magnetic field configurations

### Assumptions:
- The magnetic field is toroidal (approximate to tokamak configuration)
- No electric field is present
- No particle collisions occur
- Does not include full magnetohydrodynamics effects
- Plasma interactions are approximated as independent particles
- The system models a single charged particle (no particle interactions)

The simulation tracks the particle’s position and velocity over time under different magnetic field configurations.
### Results
In a uniform magnetic field, the charged particle follows a helical trajectory, combining circular motion perpendicular to the field with linear motion along the field direction. This results in unbounded motion, meaning the particle is not confined.

In the tokamak-like magnetic field configuration, the particle exhibits more complex motion and remains closer to the toroidal region. The combination of a position-dependent magnetic field and a restoring force leads to improved confinement compared to the uniform field case.

These results demonstrate how magnetic field geometry plays a critical role in particle confinement, which is a key principle in tokamak design.

### File Structure
particle_animation.py      # simple uniform magnetic field simulation script

toroidal_magnetic_field_simulation.py # one particle tokamak configuration script

README.md        # Project documentation

/results         # Output plots and animations

├── trajectory_uniform.gif     # animation plot from uniform magnetic field

├── trajectory-tokamk-one-particle-simulation # animation plot from one particle in a tokamak (toroidal) magnetic configuration

### Future Research
- Incorporate particle interactions and collisions to better approximate real plasma behavior
- Implement more realistic tokamak magnetic field models
- Extend the simulation to include electric fields and instabilities
- Compare results with experimental or published tokamak data


### References
Introductory Textbooks
https://phys.libretexts.org/Bookshelves/University_Physics/Physics_(Boundless)/21%3A_Magnetism/21.4%3A_Motion_of_a_Charged_Particle_in_a_Magnetic_Field

Introductory Plasma Physics 
https://ocw.mit.edu/courses/22-611j-introduction-to-plasma-physics-i-fall-2003/resources/chap1/


Yusma Siddiqi, Zeren Akkaya
Rutgers Nuclear and Fusion Society
