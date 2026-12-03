input = open("input.txt","r").read().splitlines()

data = []

for y in range(len(input)):
    for x in range(len(input)):
        if input[y][x] == "#":
            data.append((x, y))
count = 1
squares = []
for i in range(len(data)):
    for j in range(i, len(data)):
        if i == j: continue
        tree1 = data[i]
        tree2 = data[j]
        vect = (data[j][0] - data[i][0], data[j][1]-data[i][1])
        tree3 = (tree1[0]-vect[1], tree1[1]+vect[0])
        tree4 = (tree3[0]+vect[0], tree3[1]+vect[1])
        if vect[0] >= 0 and vect[1] >= 0:
            if data.__contains__(tree3) and data.__contains__(tree4):
                print(count, end=": ")
                print(tree1, tree2, tree3, tree4)
                print(vect)
                square = sorted((tree1, tree2, tree3, tree4), key=lambda x: x[0])
                if square not in squares:
                    squares.append(square)

                count += 1

print(14*'-')
print(squares)
print(len(squares))