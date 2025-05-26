import re
from functools import reduce

def input_example():
  # expected: (2*4 + 5*5 + 11*8 + 8*5)
  return 'xmul(2,4)%&mul[3,7]!@^do_not_mul(5,5)+mul(32,64]then(mul(11,8)mul(8,5))'


def input_actual():
  with open('input_actual.txt') as f:
    lines = f.read().splitlines()
  return str(lines)


def solve(strin):
  pat = re.compile(r"(mul)\((\d{1,3}),(\d{1,3})\)")
  matches = pat.findall(strin)
  print(matches)

  res = 0
  for match in matches:
    _, x, y = match
    res += int(x) * int(y)

  return res


assert solve(input_example()) == 161
print(solve(input_actual()))
