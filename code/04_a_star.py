graphA = {
    'A':[('B',4),('C',2)],
    'B':[('D',5)],
    'C':[('B',1)],
    'D':[]
}
h = {
    'A':7,
    'B':4,
    'C':6,
    'D':0
}

import heapq

def aStar(graphA,h,start,goal):
    visited = set()
    pq = [(h[start],start)]

    g_score = {node : float('inf') for node in graphA}
    g_score[start] = 0

    while pq : 
        _,node = heapq.heappop(pq)
        
        if node in visited:
            continue
            
        if node ==goal:
            print("Goal found, ", node)
            return g_score[node]

        for n,c in graphA[node]:
            if n not in visited:
                temp_g = g_score[node] + c

                if temp_g < g_score[n]:
                    g_score[n]=temp_g
                    f = temp_g + h[n]
                    heapq.heappush(pq,(f,n))
                
    return None

aStar(graphA,h,'A','D')
