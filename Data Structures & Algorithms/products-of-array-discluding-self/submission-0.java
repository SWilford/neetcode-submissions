class Solution {
    public int[] productExceptSelf(int[] nums) {
        int[] output = new int[nums.length];

        int product1 = 1;
        for(int i = 0; i < nums.length; i++) {
            output[i] = product1;
            product1 *= nums[i];
        }

        int product2 = 1;
        for (int i = nums.length - 1; i >= 0; i--) {
            output[i] *= product2;
            product2 *= nums[i];
        }

        return output;
    }
}  
