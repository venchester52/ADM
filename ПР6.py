
# ЗАДАНИЕ 2. Представления заданного графа

# 1. Матрица смежности 
adj_matrix = [
    [0, 1, 0, 1, 0],  
    [0, 0, 1, 1, 0],  
    [0, 0, 0, 0, 0],  
    [0, 0, 1, 0, 0],  
    [1, 1, 0, 1, 0]   
]

# 2. Матрица инцидентности 
inc_matrix = [
    [ 1,  1,  0,  0,  0,  0, -1,  0], 
    [-1,  0,  1,  1,  0,  0,  0, -1], 
    [ 0,  0, -1,  0, -1,  0,  0,  0], 
    [ 0, -1,  0, -1,  1, -1,  0,  0], 
    [ 0,  0,  0,  0,  0,  1,  1,  1]  
]

# 3. Список смежности
adj_list = {
    0: [1, 3],
    1: [2, 3],
    2: [],
    3: [2],
    4: [0, 1, 3]
}

# 4. Список дуг 
edge_list = [(4, 0), (0, 1), (1, 3), (3, 2), (4, 3), (1, 2), (0, 3), (4, 1)]

# 5. Упорядоченный список дуг
ordered_edge_list = sorted(edge_list)



# ЗАДАНИЕ 3. Функция для просмотра исходящих дуг

def get_outgoing_edges(graph, rep_type, v):
    """
    Возвращает список дуг, исходящих из вершины v.
    """
    edges = []
    
    if rep_type == "Матрица смежности":
        for j in range(len(graph[v])):
            if graph[v][j] == 1:
                edges.append((v, j))
                
    elif rep_type == "Матрица инцидентности":
        for e in range(len(graph[0])):
            if graph[v][e] == 1:  
                for u in range(len(graph)):
                    if graph[u][e] == -1: 
                        edges.append((v, u))
                        
    elif rep_type == "Список смежности":
        for u in graph.get(v, []):
            edges.append((v, u))
            
    elif rep_type in ("Список дуг", "Упорядоченный список дуг"):
        for edge in graph:
            if edge[0] == v:
                edges.append((edge[0], edge[1]))
                
    else:
        raise ValueError("Неизвестное представление графа")
        
    return edges



# ЗАДАНИЕ 4. Перевод между представлениями

def convert_graph(graph, src_rep, target_rep):
    """
    Переводит граф из одного представления в другое через промежуточный список дуг.
    """
    if src_rep == target_rep:
        return graph

    edges = []
    num_vertices = 0
    
    
    if src_rep == "Матрица смежности":
        num_vertices = len(graph)
        for i in range(num_vertices):
            for j in range(num_vertices):
                if graph[i][j] == 1:
                    edges.append((i, j))
                    
    elif src_rep == "Матрица инцидентности":
        num_vertices = len(graph)
        num_edges = len(graph[0]) if num_vertices > 0 else 0
        for e in range(num_edges):
            src = dst = -1
            for v in range(num_vertices):
                if graph[v][e] == 1:
                    src = v
                elif graph[v][e] == -1:
                    dst = v
            if src != -1 and dst != -1:
                edges.append((src, dst))
                
    elif src_rep == "Список смежности":
        num_vertices = len(graph)
        for v, neighbors in graph.items():
            for u in neighbors:
                edges.append((v, u))
                
    elif src_rep == "Список дуг":
        edges = graph
        if edges:
            num_vertices = max(max(u, v) for u, v in edges) + 1
        else:
            num_vertices = 0
    else:
        raise ValueError("Неизвестное исходное представление")

    
    if target_rep == "Матрица смежности":
        res = [[0] * num_vertices for _ in range(num_vertices)]
        for u, v in edges:
            res[u][v] = 1
        return res
        
    elif target_rep == "Матрица инцидентности":
        res = [[0] * len(edges) for _ in range(num_vertices)]
        for e_idx, (u, v) in enumerate(edges):
            res[u][e_idx] = 1
            res[v][e_idx] = -1
        return res
        
    elif target_rep == "Список смежности":
        res = {i: [] for i in range(num_vertices)}
        for u, v in edges:
            res[u].append(v)
        return res
        
    elif target_rep == "Список дуг":
        return edges
        
    else:
        raise ValueError("Неизвестное требуемое представление")


#