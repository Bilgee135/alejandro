class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        total_elements = len(nums1) + len(nums2)
        half = total_elements // 2
        A, B = nums1, nums2
        if len(nums1) > len(nums2):
            A, B = nums2, nums1

        L, R = 0, len(A) - 1
        while True:
            A_mid = (L + R) // 2
            B_mid = half - A_mid - 2

            A_left = A[A_mid] if A_mid >= 0 else float("-inf")
            A_right = A[A_mid + 1] if A_mid + 1 < len(A) else float("inf")
            B_left = B[B_mid] if B_mid >= 0 else float("-inf")
            B_right = B[B_mid + 1] if B_mid + 1 < len(B) else float("inf")

            if A_left <= B_right and B_left <= A_right:
                if total_elements % 2:
                    return min(A_right, B_right)
                else:
                    return (max(A_left, B_left) + min(A_right, B_right)) / 2
            elif A_left > B_right:
                R = A_mid - 1
            else:
                L = A_mid + 1