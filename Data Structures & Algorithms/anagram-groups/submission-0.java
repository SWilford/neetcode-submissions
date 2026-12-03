class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        
        if (strs.length == 0) {
            return new ArrayList<>();
        }

        HashMap<String, List> map = new HashMap<>();
        
        for (String s : strs) {
            char[] arr = s.toCharArray();
            Arrays.sort(arr);
            String ans = String.valueOf(arr);
            if (!map.containsKey(ans)) {
                map.put(ans, new ArrayList<>());
            }      
            map.get(ans).add(s);
        }

        return new ArrayList(map.values());
    }
}
