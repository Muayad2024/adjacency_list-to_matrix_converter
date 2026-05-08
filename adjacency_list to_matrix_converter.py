def adjacency_list_to_matrix(adj_list):
    # Get the number of nodes from the dictionary keys
    n = len(adj_list)
    
    # Initialize an n x n matrix filled with zeros
    matrix = [[0] * n for _ in range(n)]
    
    # Fill in the matrix based on the adjacency list
    for node, neighbors in adj_list.items():
        for neighbor in neighbors:
            matrix[node][neighbor] = 1
    
    # Print each row of the matrix
    for row in matrix:
        print(row)
    
    # Return the matrix
    return matrix
