# Роман Ковальчук Ввариант 5
import math

x, y, z = map(float, input("Введите x, y, z: ").split())

h = ((x**(y-1) + math.e**(y-1)) / (1 + x*abs(y - math.tan(z)))) * (1 + abs(y-x)) \
    + abs(y-x)**2/2 - abs(y-x)**3/3


print("h =", h)
