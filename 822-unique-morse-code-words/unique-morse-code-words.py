class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
        m_code = [".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]
        seen = set()
        for word in words:
            res = ""
            for char in word:
                res += m_code[ord(char) - ord("a")]
            seen.add(res)
        return len(seen)



        