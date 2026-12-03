class Solution {
    public boolean isAnagram(String s, String t) {

        if (s.length() != t.length()) {
            return false;
        }

        HashMap<Character, Integer> hashmap = new HashMap<>();
        HashMap<Character, Integer> hashmap2 = new HashMap<>();
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (!hashmap.containsKey(c)) {
                hashmap.put(c, 1);
            } else {
                int freq = hashmap.get(c) + 1;
                hashmap.put(c, freq);
            }
        }

        
        for (int i = 0; i < s.length(); i++) {
            char c = t.charAt(i);
            if (!hashmap2.containsKey(c)) {
                hashmap2.put(c, 1);
            } else {
                int freq = hashmap2.get(c) + 1;
                hashmap2.put(c, freq);
            }
        }

        return hashmap.equals(hashmap2);


    }
}
