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

Assumptions:
- The magnetic field is static
- No electric field is present
- The system models a single charged particle (no particle interactions)

The simulation tracks the particle’s position and velocity over time under different magnetic field configurations.
### Results

### File Structure
simulate.py      # Main simulation script
README.md        # Project documentation
/results         # Output plots and animations
### References
Introductory Textbooks
https://phys.libretexts.org/Bookshelves/University_Physics/Physics_(Boundless)/21%3A_Magnetism/21.4%3A_Motion_of_a_Charged_Particle_in_a_Magnetic_Field

Introductory Plasma Physics 
https://ocw.mit.edu/courses/22-611j-introduction-to-plasma-physics-i-fall-2003/resources/chap1/


Yusma Siddiqi, Zeren Akkaya
Rutgers Nuclear and Fusion Society
