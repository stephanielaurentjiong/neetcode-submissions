class Solution:
    def isPalindrome(self, s: str) -> bool:
        list_of_words = s.split(" ")
        
        joined_string = "".join(list_of_words).lower()
        print(joined_string)

        i = 0
        j = len(joined_string) - 1
        
        while i < j:
            char_i = joined_string[i]
            char_j = joined_string[j]
            if not char_i.isalnum():
                i += 1
            elif not char_j.isalnum():
                j -= 1
            else:
                if char_i != char_j:
                    return False
                i += 1
                j -= 1
            
        
        return True
        