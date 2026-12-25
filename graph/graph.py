import matplotlib.pyplot as plt


x = []
y = []

n = int(input("How many data points? "))


for i in range(n):
    a = int(input("Enter X value: "))
    b = int(input("Enter Y value: "))

    x.append(a)
    y.append(b)


plt.plot(x, y, marker='o')

plt.title("User Input Line Chart")
plt.xlabel("X Values")
plt.ylabel("Y Values")

plt.grid()
plt.show()