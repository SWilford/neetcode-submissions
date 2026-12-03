class Solution {
    public boolean hasDuplicate(int[] nums) {
        ArrayList<Integer> nums2 = new ArrayList<>();
        for (Integer i : nums) {
            if (nums2.contains(i)) {
                return true;
            } else {
                nums2.add(i);
            }
        }
        return false;
    }
}