input =list( open("input.txt","r").read())
wayOrder = "roygbv"
waypCount = 6
waypVal = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}
waypSortOrder = {
    'r': 6,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}

dist = 0
currWayp = 0

print(input)

data = sorted(input, key=lambda x: waypSortOrder[x], reverse=True)

for i in data:
    if waypVal[i] <= currWayp:
        dist += 6 - currWayp + waypVal[i]
    else:
        dist += waypVal[i] - currWayp
    currWayp = waypVal[i]

print(dist)



