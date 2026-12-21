class Solution {
    public int findMaxConsecutiveOnes(int[] nums) {
        if (nums.length == 1) { return nums[0]; }

        int start = 0;
        while (start < nums.length && nums[start] != 1) { start += 1; }
        int end = start;
        int best = 0;
        while (end < nums.length){
            if (nums[end] == 1) {
                if ((end - start + 1) > best){ best = end - start + 1; }
            }
            else { start = end + 1; }
            end += 1;
        }
        return best;
    }
}