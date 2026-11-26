"""Narration script. Each scene is a list of (beat_key, text). One audio clip per beat."""
SCRIPT = {
 "s0": [
  ("s0a", "The Metro Fare Mystery. Solving a three by three system with Gaussian elimination."),
 ],
 "s1": [
  ("h1", "Imagine you ride the metro every day, but today the fare display at the station is broken. You have no idea what a short, a medium, or a long trip costs."),
  ("h2", "Luckily, three friends, Aman, Riya, and Karan, kept their weekly totals."),
  ("h3", "Aman took one trip of each kind, and paid sixty rupees. Riya took two short, three medium, and one long trip, and paid one hundred ten. Karan took one short, two medium, and three long trips, and paid one hundred forty."),
  ("h4", "Can we work out the fare of each trip type, using only these three totals? Let's find out."),
 ],
 "s1b": [
  ("p1", "Each receipt gives us one equation. And each equation is a flat plane in three dimensional fare space, where the axes are the short, medium, and long fares."),
  ("p2", "The real fares must satisfy all three equations at once, so they sit at the single point where the three planes meet. Gaussian elimination is a clean way to find that point."),
 ],
 "s2": [
  ("c1", "First, let's organise the information. Writing only the numbers gives us the augmented matrix. The left block holds the coefficients, and the right column holds the totals."),
  ("c2", "Gaussian elimination uses just three legal moves, called elementary row operations. Swap two rows. Scale a row by a non zero number. Or replace a row by itself plus a multiple of another row."),
  ("c3", "The first non zero entry in each row is called its pivot. Our goal is echelon form, where every entry below a pivot is zero, forming a staircase. From there, solving is easy."),
 ],
 "s3": [
  ("v1", "But why is it safe to change the equations? Let's see it with just two equations first. x plus y equals three, and two x plus y equals four, are two lines that cross at the point one comma two."),
  ("v2", "Now replace the second equation by itself minus two times the first. The result is simply y equals two, a flat horizontal line. It looks different, but it still passes through the very same point."),
  ("v3", "The reason is simple. A point that satisfies both original equations also satisfies any combination of them. And since we can undo the step by adding the multiple back, no solution is gained or lost."),
 ],
 "s3b": [
  ("v4", "In three dimensions it is the same story. The row operation tilts one plane into a new one, but the new plane still passes through the true fare point."),
 ],
 "s4": [
  ("w1", "Let's solve it. We start with the augmented matrix. The pivot of the first column is the one in the top row, so we use row one to clear everything beneath it."),
  ("w2", "To clear the two in row two, replace row two by row two minus two times row one. Entry by entry: two minus two is zero. Three minus two is one. One minus two is minus one. And one hundred ten minus one hundred twenty is minus ten. The new row two is zero, one, minus one, minus ten."),
  ("w3", "Next, clear the one in row three. Replace row three by row three minus row one. One minus one is zero. Two minus one is one. Three minus one is two. And one hundred forty minus sixty is eighty. The new row three is zero, one, two, eighty."),
  ("w4", "Column one is done. The second pivot is the one in row two, so we use it to clear the entry below it. Replace row three by row three minus row two. One minus one is zero. Two minus minus one is three. And eighty minus minus ten is ninety. The new row three is zero, zero, three, ninety."),
  ("w5", "The matrix is now in echelon form: a staircase of pivots, with zeros below each one. Every step was reversible, so this simpler system has exactly the same solution as the original."),
  ("w6", "Now we read it from the bottom up. This is called back substitution. The last row says three z equals ninety, so z equals thirty."),
  ("w7", "Put z equals thirty into row two. y minus thirty equals minus ten, so y equals twenty."),
  ("w8", "Finally, row one. x plus twenty plus thirty equals sixty, so x equals ten."),
 ],
 "s5": [
  ("i1", "The station's fare board is back online. A short trip costs ten rupees, a medium trip twenty, and a long trip thirty."),
  ("i2", "Let's check against every receipt. Aman: ten plus twenty plus thirty is sixty. Riya: twenty plus sixty plus thirty is one hundred ten. Karan: ten plus forty plus ninety is one hundred forty. All three match."),
 ],
 "s5b": [
  ("i3", "Geometrically, the three planes meet at exactly one point: ten, twenty, thirty."),
 ],
 "s5c": [
  ("i4", "Notice that every variable column has a pivot. That is what guarantees one unique solution. If a row had turned into all zeros, there would be infinitely many solutions. And if it had become zeros equal to a non zero number, there would be no solution at all."),
 ],
 "s6": [
  ("t1", "Let's recap. One: a linear system can be written compactly as an augmented matrix. Two: row operations, swap, scale, and replace, never change the solution. Three: eliminate below each pivot to reach echelon form, then back substitute from the bottom up."),
  ("t2", "Thanks for watching. References and credits are on screen."),
 ],
}
ORDER = ["s0","s1","s1b","s2","s3","s3b","s4","s5","s5b","s5c","s6"]
