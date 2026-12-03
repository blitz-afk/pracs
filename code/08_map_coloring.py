graph = {
    0: [1, 2],
    1: [0, 2, 3],
    2: [0, 1, 3],
    3: [1, 2]
}

colors = ["Red", "Green", "Blue"]

def isSafe(node,color,assignedColors):
    for n in graph[node]:
        if assignedColors[n] == color:
            return False
    return True

def map_coloring(node,assignedColors):
    if node == len(graph) : 
        return True

    for color in colors : 
        if isSafe(node,color,assignedColors):
            assignedColors[node]=color

            if map_coloring(node+1,assignedColors) :
                return True

            assignedColors[node]=None
    return False;

assignedColors = [None] * len(graph)
map_coloring(0,assignedColors)
assignedColors
