def dfs(graph,start):
    visited=[start]
    queue=[start]

    while queue : 
        node = queue.pop()
        print(node,end=" ")

        for n in graph[node]:
            if n not in visited : 
                visited.append(n)
                queue.append(n)

dfs(graph,'A')
