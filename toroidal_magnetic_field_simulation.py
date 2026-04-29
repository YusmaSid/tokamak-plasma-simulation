import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from matplotlib.animation import FuncAnimation
import os

q = 1.0 #particles charge
m = 1.0 #particles mass

#Make radii of the tokamak
R0 = 3.0 #major radius; distance from center of torus to the plasma ring (middle of donut hole to middle of donut ring)
a = 1.0 #minor radius; thickness of donut tube

#Magnetic field function
def magnetic_field(x, y, z): #compute magnetic field depending on x, y, and z because magnetic field is not constant everywhere
    R = np.sqrt(x**2 + y**2) #making a basic toroidal field based of of ephi = (-y/R, x/R, 0), where R = sqrt(x^2 + y^2) (basically distance formula)
    if R < 1e-8:  #note that R is distance from the central vertical axis (z) (from the particle)
        return np. array([0.0, 0.0, 0.0]) #if statement basically says that if R gets really close to zero, then just show magnetic field as zero, so it doesn't crash
  
    #Toroidal magnetic field
    B0 = 4.0 #starting strength value of magnetic field 
    Bphi = B0 / R #Bphi means toroidal magnetic field strength (phi meaning direction is going arnd the axis)
    #this equation comes from the idea that Bϕ∝R1 (the toroidal magnetic field is proportional to 1/R) b/c it is stronger closer to the center and weaker when further from it
    #ephi equation used below 
    Bx = -Bphi * y / R 
    By = Bphi * x / R
    Bz = 0.0

    return np.array([Bx, By, Bz]) #total magnetic field (toroidal part plus the added poloidal)

def restoring_acceleration(x, y, z):
    R = np.sqrt(x**2 + y**2)
    if R < 1e-8:
        return np.array ([0.0, 0.0, 0.0])
    center_x = R0 * x / R
    center_y = R0 * y / R
    center_z = 0.0

    dx = x - center_x
    dy = y - center_y
    dz = z - center_z

    k = 2.0

    ax_restore = -k * dx
    ay_restore = -k * dy
    az_restore = -k * dz
    
    return np.array([ax_restore, ay_restore, az_restore])

def Lorentz(t, state): 
    x, y, z, vx, vy, vz = state #same as before; positions and velocities
    v = np.array([vx, vy, vz]) #built from velocity components

    B = magnetic_field(x, y, z) #magnetic field at particles current position
    a_lorentz = (q / m) * np.cross(v, B) #same physics as other code 
    a_restore = restoring_acceleration(x, y, z)

    accel = a_lorentz + a_restore #m makes it acclerate, so calling it accel instead of force

    return [vx, vy, vz, accel[0], accel[1], accel[2]]


state0 = [R0 + 0.3, 0.0, 0.0, 0.0, 1.4, 0.2] #R0 + 0.3 is the start near the plasma ring
#in a tokamak particles dont start at origin, so here, it's starting near the torus

tspan = [0, 80]
t_eval = np.linspace(0, 80, 400) 

sol = solve_ivp(Lorentz, tspan, state0, t_eval=t_eval) #solves differential equation (particle's motion)

fig = plt.figure()
ax = fig.add_subplot(projection='3d') #makes the figure and 3d plotting space

u = np.linspace(0, 2 * np.pi, 60)
v = np.linspace(0, 2 * np.pi, 30)
U, V = np.meshgrid(u, v) #these draw the torus so the particle isn't just moving in empty space (easier to image tokamak)

X_torus = (R0 + a * np.cos(V)) * np.cos (U)
Y_torus = (R0 + a * np.cos(V)) * np.sin (U)
Z_torus = a * np.sin(V) #these are the parametric torus equations

ax.plot_surface(X_torus, Y_torus, Z_torus, alpha=0.2) #plots torus as light transparent surface

line, = ax.plot([], [], [], lw=2, color='deeppink') #from other code; particle path line

particle, = ax.plot([], [], [], marker='o', color='deeppink') #adds moving point to particle so it's easier to see

def update(frame):
    xdata = sol.y[0][:frame] #from before; updates path up to current frame
    ydata = sol.y[1][:frame]
    zdata = sol.y[2][:frame]

    line.set_data(xdata, ydata)
    line.set_3d_properties(zdata)

    if frame > 0:
        particle.set_data([sol.y[0][frame - 1]], [sol.y[1][frame - 1]])
        particle.set_3d_properties([sol.y[2][frame - 1]])
    return line, particle

animation = FuncAnimation(fig, update, frames=len(t_eval), interval=1) #makes animation

ax.set_xlim(-5, 5)
ax.set_ylim(-5, 5)
ax.set_zlim(-2, 2) #axis limits; made it bigger cause tokamak in code is bigger

ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('z')

ax.set_title('Tokamak-Like Charged Particle in Motion') #title

base_dir = os.path.dirname(__file__)
results_dir = os.path.join(base_dir, "results")
os.makedirs(results_dir, exist_ok=True)

filepath = os.path.join(results_dir, "trajectory-tokamak-one-particle.gif")
print("Saving to:", filepath)

animation.save(filepath, writer="pillow")

plt.show()