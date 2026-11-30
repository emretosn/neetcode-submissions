func uniquePaths(m int, n int) int {
	memo := make(map[[2]int]int)

	var dfs func(i, j int) int
	dfs = func(i, j int) int {
		if i == 1 || j == 1 {
			return 1
		}
		if v, ok := memo[[2]int{i,j}]; ok {
			return v
		} 
		memo[[2]int{i,j}] = dfs(i-1, j) + dfs(i, j-1)
		return memo[[2]int{i,j}]
	}
	return dfs(m, n)
}