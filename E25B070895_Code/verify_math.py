"""Independent check of every number shown in the video (exact arithmetic with fractions)."""
from fractions import Fraction as F
A = [[F(1), F(1), F(1), F(60)], [F(2), F(3), F(1), F(110)], [F(1), F(2), F(3), F(140)]]
def show(tag): print(tag, [[int(x) for x in r] for r in A])
show("start         ")
A[1] = [a - 2 * b for a, b in zip(A[1], A[0])]; show("R2-2R1       "); assert A[1] == [0, 1, -1, -10]
A[2] = [a - b for a, b in zip(A[2], A[0])];     show("R3-R1        "); assert A[2] == [0, 1, 2, 80]
A[2] = [a - b for a, b in zip(A[2], A[1])];     show("R3-R2        "); assert A[2] == [0, 0, 3, 90]
z = A[2][3] / A[2][2]; y = (A[1][3] - A[1][2] * z) / A[1][1]; x = (A[0][3] - A[0][1] * y - A[0][2] * z) / A[0][0]
print("x,y,z =", x, y, z); assert (x, y, z) == (10, 20, 30)
for name, (a, b, c, tot) in zip(["Aman", "Riya", "Karan"], [(1, 1, 1, 60), (2, 3, 1, 110), (1, 2, 3, 140)]):
    assert a * x + b * y + c * z == tot, name
print("receipts: 60, 110, 140 all match")
# 2x2 example from scene 3:  x+y=3, 2x+y=4 meet at (1,2); R2-2R1 gives -y=-2
assert 1 + 2 == 3 and 2 * 1 + 2 == 4 and (2 * 1 + 2) - 2 * (1 + 2) == 4 - 2 * 3 == -2
# 3D planes pass through (10,20,30): 60 / 110 / 140 and the new plane y - z = -10
assert 10 + 20 + 30 == 60 and 2 * 10 + 3 * 20 + 30 == 110 and 10 + 2 * 20 + 3 * 30 == 140 and 20 - 30 == -10
print("ALL CHECKS PASSED")
