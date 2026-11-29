func maxSubArray(nums []int) int {
	gSum, lSum := nums[0], nums[0]
	for _, n := range nums[1:] {
		lSum = max(n, lSum+n)
		gSum = max(gSum, lSum)
	}
	return gSum
}