""" Graphs stuff in 3D
"""

import matplotlib.pyplot as plt
import numpy as np

# fig, ax = plt.subplots(subplot_kw={"projection": "3d"})

X = np.arange(-2, 2, 0.001)
Y = np.arange(-2, 2, 0.001)
X, Y = np.meshgrid(X, Y)

Zi = np.imag((X+Y*1j)**13 - (X+Y*1j)**12 + 0.02)
Zr = np.real((X+Y*1j)**13 - (X+Y*1j)**12 + 0.02)

# fig = plt.figure()
# ax = fig.add_subplot(111, projection="3d")

# surf = ax.plot_surface(X, Y, Z, linewidth=0, antialiased=False)



x_zeros = [-0.690890994785500, 0.841601766834210, 0.971814126106440, -0.605703899023554,
           -0.605703899023554, -0.369429329185584, -0.369429329185584, -0.0353663442747639,
           -0.0353663442747639, 0.322047577090899, 0.322047577090899, 0.627189546315427,
           0.627189546315427]
y_zeros = [0, 0, 0, -0.335957493438026, 0.335957493438026, -0.592375670603636, 0.592375670603636,
           -0.707434877060312, 0.707434877060312, -0.650190725550128, 0.650190725550128,
           -0.423936587880500, 0.423936587880500]
z_zeros = [0]*13
# print(z_zeros)
# ax.scatter(x_zeros, y_zeros, z_zeros)

# plt.show()
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d', computed_zorder=False)
# 3D surface plot

# ax.set_zscale("log")
ax.set_zlim3d(-1, 1)

Zi = np.clip(Zi, -1, 1)
Zr = np.clip(Zr, -1, 1)

ax.plot_surface(X, Y, Zi, rstride=25,cstride=25)
ax.scatter(x_zeros, y_zeros, color='red', s=10)

ax.set_xlabel('Re')
ax.set_ylabel('Im')
ax.set_zlabel('Im(f(x))')
# Set Tile
ax.set_title('Imaginary')

DELTAS = [(1,0), (-1,0), (0,1), (0,-1)]

LIM = 2
RESOLUTION = 200

X = np.arange(-LIM, LIM, 1/RESOLUTION)
Y = np.arange(-LIM, LIM, 1/RESOLUTION)
X, Y = np.meshgrid(X, Y)

# def f(z):
#     return z*13 + 5*z**10 - 6*z**8 + 10*z**4 - 10*z**3 + z - 1

def f(z):
    """The function to graph"""
    return z**13 - z**12 + 0.02

Zi = np.imag(f(X+Y*1j))
Zr = np.real(f(X+Y*1j))




to_plot_x = []
to_plot_y = []

for xind, xval in enumerate(X[0]):
    for yind, yval in enumerate(Y[0]):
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
            to_plot_x.append(xval)
            to_plot_y.append(Y[yind][xind])


ax.scatter(to_plot_y, to_plot_x, s=0.1, color="red") # type: ignore Its actually wrong type hinting XD

# ax = fig.add_subplot(122, projection='3d', computed_zorder=False)
# ax.set_zlim3d(-1, 1)
# ax.plot_surface(X, Y, Zr, rstride=25,cstride=25)

# # ax.plot_surface(X, Y, np.zeros(X.shape))

# # Plot the single 3d point on the same axis
# ax.scatter(x_zeros, y_zeros, z_zeros, color='red', s=10)

# # Set x,y & z label
# ax.set_xlabel('Re')
# ax.set_ylabel('Im')
# ax.set_zlabel('Re(f(x))')
# # Set Tile
# ax.set_title('Real')

#plt.savefig("thing.mtl")


plt.show()
