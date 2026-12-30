import math
import matplotlib.pyplot as plt
g = 9.81
rho_air = 1.225
cd = 0.5

print("Rocket Trajectory Simulator")
mass = float(input("Enter rocket mass (kg): "))
speed = float(input("Enter rocket speed (m/s): "))
angle = float(input("Enter launch angle: "))
rad = float(input("Enter the radius of the widest part of the rocket (m): "))
v_wind = float(input("Enter wind velocity (m/s): "))
print(" ")
print(" ")

area = math.pi * rad**2
def drag_force(v):
    drag = (rho_air*cd*area*(v**2))/2
    return drag

angle_rad = math.radians(angle)

vx = speed * math.cos(angle_rad)
vy = speed * math.sin(angle_rad)

t_vertex = vy/g
t_total = (2*vy)/g
h = (vy**2)/(2*g)
d = vx*t_total

F_drag = drag_force(speed)
a_drag = F_drag/mass

print("Maximum Height reached:", round(h, 5), "m")
print("Maximum Distance traveled:", round(d, 5), "m")
print("Flight time:", round(t_total, 5), "s")
print("Drag Force (at launch):", round(F_drag, 5), "N")
print("Drag Acceleration (at launch)", round(a_drag, 5), "ms^-2")

distance = []
height = []

for i in range(1001):
    t = (t_total * i )/ 1000
    x = t*vx
    y = (t*vy) - (g*(t**2))/2
    distance.append(x)
    height.append(y)

plt.plot(distance, height, label="Flight Path")

dt = 0.001
x = 0
y = 0
simdist = [0]
simheight = [0]

while y>= 0:
    vrel = vx - v_wind
    v = math.sqrt(vrel**2 + vy**2)
    F_drag = drag_force(v)
    a_drag = F_drag/mass
    ax = (a_drag * vrel)/v
    ay = (a_drag * vy)/v
    vx = vx-(ax*dt)
    vy = vy - ((g+ay)*dt)
    x = x + (vx*dt)
    y = y + (vy*dt)
    simdist.append(x)
    simheight.append(y)

print(round(max(simheight), 5))
print(simdist[-1])

plt.plot(simdist, simheight, label="Simulation", linestyle="--")
plt.title("Rocket Sim")


plt.xlabel("Distance (m)")
plt.ylabel("Height (m)")
plt.grid()
plt.scatter(d/2,h, color="red", label="Peak")
plt.axis("equal")
plt.legend()
plt.show()
