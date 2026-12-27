class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
        m_code = [".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]
        s = set()
        for word in words:
            res = ""
            for char in word:
                res += m_code[ord(char) - ord("a")]
            s.add(res)
        return len(s)



        