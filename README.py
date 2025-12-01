# second-code
a, b = map(int, input().split())
if a <= b and a != 0:
  count = 0
  while a <= b:
    a *= 3
    b *= 2
    count += 1
  print(count)
