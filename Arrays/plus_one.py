a = [9,9,9]

carry = 1
i = len(a) - 1

while i >= 0 and carry:
    a[i] += carry
    carry = a[i] // 10
    a[i] %= 10
    i -= 1

if carry:
    a.insert(0, carry)

print(a)