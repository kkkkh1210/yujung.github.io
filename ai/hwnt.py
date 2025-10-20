import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def f(x): return 2**x + x**2 - 2
def df(x): return np.log(2)*2**x + 2*x
def newton_step(x): return x - f(x)/df(x)

fig, ax = plt.subplots()
x_vals = np.linspace(-2, 1, 400)
y_vals = f(x_vals)
line, = ax.plot(x_vals, y_vals, label='f(x)')
point, = ax.plot([], [], 'ro')
trace, = ax.plot([], [], 'r--')
ax.axhline(0, color='black', lw=0.5, ls='--')
ax.legend()
ax.set_title("Newton's Method Animation")
ax.set_xlim(-2, 1)
ax.set_ylim(-2, 3)

x0 = -1.5
xs = [x0]
for _ in range(5): xs.append(newton_step(xs[-1]))

def animate(i):
    if i == 0:
        point.set_data([], [])
        trace.set_data([], [])
    else:
        x = xs[i-1]
        y = f(x)
        next_x = xs[i]
        point.set_data([x], [y])
        trace.set_data([x, next_x], [y, 0])
    return point, trace

ani = FuncAnimation(fig, animate, frames=len(xs), interval=1000, repeat=False)
plt.show()
