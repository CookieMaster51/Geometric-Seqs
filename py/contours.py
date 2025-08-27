"""THE ZERO CONTOURS OF """

import matplotlib.pyplot as plt
import numpy as np

DELTAS = [(1,0), (-1,0), (0,1), (0,-1)]

LIM = 2
RESOLUTION = 100

X = np.arange(-LIM, LIM, 1/RESOLUTION)
Y = np.arange(-LIM, LIM, 1/RESOLUTION)
X, Y = np.meshgrid(X, Y)

# def f(z):
#     return z*13 + 5*z**10 - 6*z**8 + 10*z**4 - 10*z**3 + z - 1

def f(z):
    """The function that is contoured"""
    return z**13 - z**12 + 0.02

Zi = np.imag(f(X+Y*1j))
Zr = np.real(f(X+Y*1j))




to_plot_x = []
to_plot_y = []

for xind, xval in enumerate(X[0]):
    for yind, yval in enumerate(Y[xind]):
        if Zi[xind][yind] > 0:
            for delta in DELTAS:
                try:
                    if Zi[xind + delta[0]][yind + delta[1]] < 0 \
                        and yind + delta[1] >= 0 and xind + delta[0] >= 0:
                        to_plot_x.append(xval + delta[0]/(2*RESOLUTION))
                        to_plot_y.append(Y[yind][xind] + delta[1]/(2*RESOLUTION))
                        break
                except IndexError:
                    pass

        elif Zi[xind][yind] < 0:
            for delta in DELTAS:
                try:
                    if Zi[xind + delta[0]][yind + delta[1]] > 0 \
                        and yind + delta[1] >= 0 and xind + delta[0] >= 0:
                        to_plot_x.append(xval + delta[0]/(2*RESOLUTION))
                        to_plot_y.append(Y[yind][xind] + delta[1]/(2*RESOLUTION))
                        break
                except IndexError:
                    pass

        else:
            to_plot_x.append(xval + delta[0]/(2*RESOLUTION))
            to_plot_y.append(Y[yind][xind] + delta[1]/(2*RESOLUTION))

fig = plt.figure()
ax = fig.add_subplot(111)
ax.scatter(to_plot_y, to_plot_x, 0.2)


to_plot_x = []
to_plot_y = []

for xind, xval in enumerate(X[0]):
    for yind, yval in enumerate(Y[0]):
        if Zr[xind][yind] > 0:
            for delta in DELTAS:
                try:
                    if Zr[xind + delta[0]][yind + delta[1]] < 0 \
                        and yind + delta[1] >= 0 and xind + delta[0] >= 0:
                        to_plot_x.append(xval + delta[0]/(2*RESOLUTION))
                        to_plot_y.append(Y[yind][xind] + delta[1]/(2*RESOLUTION))
                        break
                except IndexError:
                    pass

        elif Zr[xind][yind] < 0:
            for delta in DELTAS:
                try:
                    if Zr[xind + delta[0]][yind + delta[1]] > 0 \
                        and yind + delta[1] >= 0 and xind + delta[0] >= 0:
                        to_plot_x.append(xval + delta[0]/(2*RESOLUTION))
                        to_plot_y.append(Y[yind][xind] + delta[1]/(2*RESOLUTION))
                        break
                except IndexError:
                    pass

        else:
            to_plot_x.append(xval + delta[0]/(2*RESOLUTION))
            to_plot_y.append(Y[yind][xind] + delta[1]/(2*RESOLUTION))

ax.scatter(to_plot_y, to_plot_x, 0.2, "red")

xs = [np.cos(x*np.pi/26)*y+1/13 for x in range(27) for y in np.arange(0, LIM, 0.01)]*2
ys = [np.sin(x*np.pi/26)*y for x in range(27) for y in np.arange(0, LIM, 0.01)] + \
     [-np.sin(x*np.pi/26)*y for x in range(27) for y in np.arange(0, LIM, 0.01)]

ax.scatter(xs, ys, s=0.05)

plt.gca().legend(("Im", "Re", "Shifted roots of unity"), loc="upper right")
plt.gca().set_xlabel("Re")
plt.gca().set_ylabel("Im")
ax.axes.set_aspect("equal")
plt.title("Zero Contours of z^13 - z^12 + 0.02")

plt.show()
