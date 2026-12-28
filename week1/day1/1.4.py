a = 10
b = a
b += 5

print(a)
print(b)
print(a is b)

a = [10, 20]
b = a
b += [30]

print(a)
print(b)
print(a is b)

a = (10, 20)
b = a
b += (30,)

print(a)
print(b)
print(a is b)

a = ([10, 20], 30)
b = a
b[0].append(40)

print(a)
print(b)
print(a is b)
print(a[0] is b[0])