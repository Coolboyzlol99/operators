#Starting print
print("In this program we will take height of a number of trees and calculate the sum and average heights.")

#Height of trees
t1 = int(input("Enter the height of the 1st tree "))
t2 = int(input("Enter the height of the 2nd tree "))
t3 = int(input("Enter the height of the 3rd tree "))
t4 = int(input("Enter the height of the 4th tree "))
t5 = int(input("Enter the height of the 5th tree "))

#Sum of heights
s1 = (t1+t2+t3+t4+t5)
print("The sum of the heights of the trees are:", s1)

#Average height
a = (s1/5)
print("The average height of a tree is:", a)
