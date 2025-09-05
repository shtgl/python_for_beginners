import random

a = []
# n = 10
for i in range(0, 10):
  a.append(random.randrange(1, 9))

print(f"Congratulations for getting {a[-1]}") if a[-1] == 7 else print(a)
