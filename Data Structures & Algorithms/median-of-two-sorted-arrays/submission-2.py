class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # Setting A and B (A must be shorter)
        A = nums1
        B = nums2

        if len(A) > len(B):
            A, B = B, A
        
        # Total and half length 
        total = len(A) + len(B)
        half = total // 2

        # Binary search on A
        l, r = 0, len(A) - 1

        while True:
            i = (l + r) // 2 # Mid point for A
            j = half - i - 2 # Mid point for B

            # Comparing A's left section biggest number vs B's right section smallest number 
            # Vice versa

            ALeft = A[i] if i >= 0 else float("-infinity")
            ARight = A[i + 1] if i + 1 < len(A) else float("infinity")
            BLeft = B[j] if j >= 0 else float("-infinity")
            BRight = B[j + 1] if j + 1 < len(B) else float("infinity")

            if ALeft <= BRight and BLeft <= ARight:
                # Check the total len is odd or even 
                if total % 2:
                   return min(ARight, BRight)
                else:
                    return (max(ALeft, BLeft) + min(ARight, BRight)) / 2
            elif ALeft > BRight:
                r = i - 1
            else:
                l = i + 1


            