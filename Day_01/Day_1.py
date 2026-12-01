input = open("input.txt","r").read().splitlines()

data = list(map(int, input))

numbers = {}

for i in data:
    numbers[i] = numbers.get(i, 0) + 1

numbers = sorted(numbers.items(), key=lambda x: x[1], reverse=True)
print("one star:")
print(numbers[0][0] * numbers[1][0] * numbers[2][0])
print("two star:")
print(numbers[-1][0] * numbers[-2][0] * numbers[-3][0])
