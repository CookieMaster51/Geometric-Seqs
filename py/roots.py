"""Really inefficiently finds roots"""

import sympy
import matplotlib.pyplot as plt
import matplotlib.patches as ptch

z = sympy.symbols("z")

equation = sympy.Eq(z**13 - z**12 + 0.02,0)
# equation = sympy.Eq(z**13 + z**9 - z**6 - 3*z**2 + 5*z + 1, 0)

sols = sympy.solve(equation, z)

to_graph_x = []
to_graph_y = []

for sol in sols:
    # sol = sympy.N(sol)
    try:
        thing = sol.as_two_terms()
        to_graph_x.append(thing[0])
        to_graph_y.append(thing[1].as_two_terms()[0])
        print((thing[0] - 1/5)**2 + thing[1].as_two_terms()[0]**2)
    except AttributeError:
        to_graph_x.append(sol)
        to_graph_y.append(0)
        print(sol**2)

print(to_graph_x, to_graph_y)

plt.scatter(to_graph_x, to_graph_y)
ax = plt.gca()
elipse = ptch.Ellipse((1/13-0.037, 0), 1.46, 1.43)
elipse.set_fill(False)
ax.add_patch(elipse)
plt.show()
