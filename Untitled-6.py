order = []

            visited[start] = True

            while queue.front!=-1:
                current = queue.delete_queue()
                bfs_order.append(current)

                for neighbor in range(self.vertices):
                    if self.adj_matrix[current][neighbor] == 1 and not visited[neighbor]:
                        visited[neighbor] = True
                        queue.insert_queue(neighbor)
            print(f"BFS starting from vertex {start}: ", end='')
            return bfs_order

    def dfs(self, start):
        if (0 <= start < self.vertices):
            visited = [False] * self.vertices
            stack = Stack()
            stack.push(start)
            dfs_order = []

            while not (stack.is_empty()):
                current = stack.pop()

                if not visited[current]:
                    visited[current] = True
                    dfs_order.append(current)

                    # Push neighbors to the stack in reverse order to maintain order
                    for neighbor in range(self.vertices - 1, -1, -1):
                        if self.adj_matrix[current][neighbor] == 1 and not visited[neighbor]:
                            stack.push(neighbor)
            print(f"DFS starting from vertex {start}: ", end='')
            return dfs_order

    def display(self):
        print("Adjacency matrix: ")
        for row in self.adj_matrix:
            print(" ".join(map(str, row)))

g = Graph(6)
g.add_edge(0, 1)
g.add_edge(0, 4)
g.add_edge(1, 0)
g.add_edge(1, 3)
g.add_edge(2, 4)
g.add_edge(3, 1)
g.add_edge(3, 4)
g.add_edge(4, 0)
g.add_edge(4, 3)
g.add_edge(4, 2)
g.add_edge(4, 5)
g.add_edge(5, 4)
g.display()


print(g.bfs(1))
print(g.dfs(1))