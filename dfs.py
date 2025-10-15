graph={
    'A' :['B','C'],
    'B' :['D','E'],
    'D' :[],
    'E' :[],
    'C' :['F'],
    'F' :[]
    }
visited=set()
def dfs(visited,graph,node):
    if node not in visited:
        print(node,end=" ")
        for neighbour in graph[node]:
            dfs(visited,graph,neighbour)
dfs(visited,graph,'A')            
