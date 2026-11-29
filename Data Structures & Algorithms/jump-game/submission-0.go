func canJump(nums []int) bool {
    ret := 0
	for i, n := range nums {
		ret = max(ret-1, n)
		if i < len(nums)-1 && ret == 0 {
			return false
		}
	}
	return true
}