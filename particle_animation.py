import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from matplotlib.animation import FuncAnimation
import os

# Define constants
q = 1.0
m = 1.0
B = np.array([0, 0, 1.0]) # creating a uniform magnetic field

# creating Lorentz force 
def Lorentz(t, state):
    x, y, z, vx, vy, vz = state
    v = np.array([vx, vy, vz]) #particle velocity

    force = (q/m) * np.cross(v, B)

    return [vx, vy, vz, force[0], force[1], force[2]]

# initial conditions
state0 = [0, 0, 0, 1, 0, 0.5]

tspan = [0,20]
t_eval = np.linspace(0, 20, 1000)

sol = solve_ivp(Lorentz, tspan, state0, t_eval=t_eval)

# plotting empty line
fig = plt.figure()
ax = fig.add_subplot(projection='3d')
line, = ax.plot([], [], [], lw = 2)

# creating axis labels and title
ax.set_xlabel("x (arb. units)")
ax.set_ylabel("y (arb. units)")
ax.set_zlabel("z (arb. units)")
ax.set_title("3D Charged Particle Dynamics Simulation in a Uniform Magnetic Field")

# updating line
def update(frame):
    line.set_data(sol.y[0][:frame], sol.y[1][:frame])
    line.set_3d_properties(sol.y[2][:frame])
    return line,

# animation object
animation = FuncAnimation(fig, update, frames=len(t_eval), interval=20)
ax.set_xlim(-2, 2)
ax.set_ylim(-2, 2)
ax.set_zlim(-2, 2)

base_dir = os.path.dirname(__file__)
results_dir = os.path.join(base_dir, "results")
os.makedirs(results_dir, exist_ok=True)

filepath = os.path.join(results_dir, "trajectory-uniform.gif")
print("Saving to:", filepath)

animation.save(filepath, writer="pillow")

plt.show()