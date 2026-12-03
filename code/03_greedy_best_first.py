graphH = {
    'A':['B','C'],
    'B':['D'],
    'C':['D'],
    'D':[]
}
h = {
    'A':6,
    'B':4,
    'C':2,
    'D':0
}

import heapq

def gbfs(graphH,h,start,goal):
    visited = set()
    pq = [(h[start],start)];

    while pq:
        _,node = heapq.heappop(pq)

        if node in visited:
            continue
        print(node,end=" ")
        visited.add(node)

        if node == goal:
            return

        for n in graphH : 
            if n not in visited : 
                heapq.heappush(pq,(h[n],n))

gbfs(graphH,h,'A','C')
