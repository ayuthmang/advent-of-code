def input_():
  with open('input.txt', 'r') as file:
    lines = file.read().splitlines()
  return lines


def process(lines):
  cnt_safe = 0

  for line in lines:
    nums = list(map(int,line.split(' ')))

    if check_is_safe(nums):
      # print('safe')
      cnt_safe += 1

  return cnt_safe


def check_is_safe(nums):
  diffs = [(nums[i-1] - nums[i]) for i in range(1, len(nums))]

  if all(i > 0 for i in diffs) or all(i < 0 for i in diffs):
    pass
  else:
    return False

  for i in map(abs, diffs):
    if i == 1 or i == 2 or i == 3:
      continue
    return False

  return True

assert check_is_safe([7, 6, 4, 2, 1]) == True
assert check_is_safe([1, 2, 7, 8, 9]) == False
assert check_is_safe([1, 3, 2, 4, 5]) == False
assert check_is_safe([8, 6, 4, 4, 1]) == False
assert check_is_safe([1, 3, 6, 7, 9]) == True

print(process(input_()))
