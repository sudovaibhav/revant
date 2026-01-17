import sys

if len(sys.argv) == 4:
    a = int(sys.argv[1])
    b = int(sys.argv[2])
    c = int(sys.argv[3])
else:
    print("Invalid input. Using default values.")
    a, b, c = 10, 20, 30

greatest = a
if b > greatest:
    greatest = b
if c > greatest:
    greatest = c

print("A =", a)
print("B =", b)
print("C =", c)
print("Greatest number is:", greatest)




git init
git add .
git commit -m "Greatest of three numbers using sys.argv"
git branch -M main
git remote add origin https://github.com/sudovaibhav/revant.git
git push -u origin main
