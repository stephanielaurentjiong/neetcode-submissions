class Solution:

    def encode(self, strs: List[str]) -> str:
        # Plan:
            # For each string, prefix with the length, then a delimiter, then the string itself. 
            # The delimeter is the stopper reading each string. 
            encoded = []
            for s in strs:
                encoded.append(f"{len(s)}#{s}")

            return "".join(encoded)

    def decode(self, s: str) -> List[str]:
        # Plan:
            # Use two pointer: j to find the delimiter, and i to point the 
            # first digit and later point to the first char of the word
            # i + len of the correspoding char = the final stop of slicing the char.
            result = []

            i = 0
            while i < len(s):
                # j is always start from wherever i is
                # 5#Hello5#World
                #   i
                #    j

                j = i
                while s[j] !=  "#":
                    j += 1
                
                # Now i points to the first digit of the length 
                # and j points to the the delimeter
                # Handles multiple digit
                length = int(s[i:j])

                # Set i to the char after #
                i = j + 1

                # Slice from [j: i + length]
                result.append(s[i : i + length])
                
                i += length

            return result




                    




