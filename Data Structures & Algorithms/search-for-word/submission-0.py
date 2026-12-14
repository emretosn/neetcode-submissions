class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        directions = [[1,0],[0,1],[-1,0],[0,-1]]
        visited = set()

        def dfs(i, j: int, rest: str) -> bool:
            if len(rest) == 0:
                return True 
            if i < 0 or i >= len(board) or j < 0 or j >= len(board[0]):
                return False
            if (i, j) in visited:
                return False
            if board[i][j] != rest[0]:
                return False
            else:
                visited.add((i,j))
                for d in directions:
                    if dfs(i+d[0], j+d[1], rest[1:]):
                        return True
                visited.remove((i,j))
            return False

        for i, b in enumerate(board):
            for j in range(len(b)):
                if dfs(i, j, word):
                    return True
        return False