func combinationSum(nums []int, target int) [][]int {
	var results [][]int
	var combo []int
	
	var dfs func(int, int)
	dfs = func(start, remaining int) {
		if remaining == 0 {
			tmp := make([]int, len(combo))
			copy(tmp, combo)
			results = append(results, tmp)
			return
		} else if remaining < 0 {
			return
		}

		for i := start; i < len(nums); i++ {
			combo = append(combo, nums[i])
			dfs(i, remaining-nums[i])
			combo = combo[:len(combo)-1]
		}
	}

	dfs(0, target)
	return results
}