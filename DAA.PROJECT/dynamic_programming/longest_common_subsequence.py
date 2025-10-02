"""
Longest Common Subsequence (LCS) Problem Implementations
Various approaches to solve LCS with optimizations and applications.
"""

from typing import List, Tuple, Dict, Optional
import time

class LCSSolver:
    """Comprehensive LCS problem solver with multiple approaches."""
    
    def __init__(self):
        self.memo = {}
    
    def lcs_recursive(self, text1: str, text2: str, m: Optional[int] = None, 
                     n: Optional[int] = None) -> int:
        """
        LCS using naive recursion.
        
        Time Complexity: O(2^(m+n))
        Space Complexity: O(m+n) - recursion stack
        
        Args:
            text1: First string
            text2: Second string
            m: Length of first string (default: len(text1))
            n: Length of second string (default: len(text2))
        
        Returns:
            Length of longest common subsequence
        """
        if m is None:
            m = len(text1)
        if n is None:
            n = len(text2)
        
        # Base case
        if m == 0 or n == 0:
            return 0
        
        # If characters match
        if text1[m - 1] == text2[n - 1]:
            return 1 + self.lcs_recursive(text1, text2, m - 1, n - 1)
        
        # If characters don't match
        return max(self.lcs_recursive(text1, text2, m - 1, n),
                  self.lcs_recursive(text1, text2, m, n - 1))
    
    def lcs_memoized(self, text1: str, text2: str, m: Optional[int] = None, 
                    n: Optional[int] = None, memo: Optional[Dict] = None) -> int:
        """
        LCS using memoization (top-down DP).
        
        Time Complexity: O(m*n)
        Space Complexity: O(m*n)
        
        Args:
            text1: First string
            text2: Second string
            m: Length of first string
            n: Length of second string
            memo: Memoization dictionary
        
        Returns:
            Length of longest common subsequence
        """
        if m is None:
            m = len(text1)
        if n is None:
            n = len(text2)
        if memo is None:
            memo = {}
        
        # Base case
        if m == 0 or n == 0:
            return 0
        
        # Check if already computed
        if (m, n) in memo:
            return memo[(m, n)]
        
        # If characters match
        if text1[m - 1] == text2[n - 1]:
            result = 1 + self.lcs_memoized(text1, text2, m - 1, n - 1, memo)
        else:
            # If characters don't match
            result = max(self.lcs_memoized(text1, text2, m - 1, n, memo),
                        self.lcs_memoized(text1, text2, m, n - 1, memo))
        
        memo[(m, n)] = result
        return result
    
    def lcs_dp(self, text1: str, text2: str) -> Tuple[int, str]:
        """
        LCS using dynamic programming (bottom-up).
        
        Time Complexity: O(m*n)
        Space Complexity: O(m*n)
        
        Args:
            text1: First string
            text2: Second string
        
        Returns:
            Tuple of (LCS length, LCS string)
        """
        m, n = len(text1), len(text2)
        
        # Create DP table
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        # Fill DP table
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        
        # Backtrack to find LCS string
        lcs_str = ""
        i, j = m, n
        while i > 0 and j > 0:
            if text1[i - 1] == text2[j - 1]:
                lcs_str = text1[i - 1] + lcs_str
                i -= 1
                j -= 1
            elif dp[i - 1][j] > dp[i][j - 1]:
                i -= 1
            else:
                j -= 1
        
        return dp[m][n], lcs_str
    
    def lcs_optimized(self, text1: str, text2: str) -> int:
        """
        LCS with space optimization (only length).
        
        Time Complexity: O(m*n)
        Space Complexity: O(min(m,n))
        
        Args:
            text1: First string
            text2: Second string
        
        Returns:
            Length of longest common subsequence
        """
        m, n = len(text1), len(text2)
        
        # Make sure text1 is the shorter string for space optimization
        if m > n:
            text1, text2 = text2, text1
            m, n = n, m
        
        # Use only two rows
        prev = [0] * (m + 1)
        curr = [0] * (m + 1)
        
        for i in range(1, n + 1):
            for j in range(1, m + 1):
                if text2[i - 1] == text1[j - 1]:
                    curr[j] = prev[j - 1] + 1
                else:
                    curr[j] = max(prev[j], curr[j - 1])
            
            prev, curr = curr, prev
        
        return prev[m]
    
    def lcs_multiple(self, texts: List[str]) -> Tuple[int, str]:
        """
        LCS of multiple strings.
        
        Time Complexity: O(n^k * L) where k is number of strings, L is average length
        Space Complexity: O(n^k)
        
        Args:
            texts: List of strings
        
        Returns:
            Tuple of (LCS length, LCS string)
        """
        if not texts:
            return 0, ""
        
        if len(texts) == 1:
            return len(texts[0]), texts[0]
        
        if len(texts) == 2:
            return self.lcs_dp(texts[0], texts[1])
        
        # For multiple strings, use recursive approach
        # Find LCS of first two strings
        lcs_length, lcs_str = self.lcs_dp(texts[0], texts[1])
        
        # Find LCS of result with remaining strings
        for i in range(2, len(texts)):
            lcs_length, lcs_str = self.lcs_dp(lcs_str, texts[i])
        
        return lcs_length, lcs_str
    
    def lcs_all_subsequences(self, text1: str, text2: str) -> List[str]:
        """
        Find all longest common subsequences.
        
        Args:
            text1: First string
            text2: Second string
        
        Returns:
            List of all LCS strings
        """
        m, n = len(text1), len(text2)
        
        # Create DP table
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        # Fill DP table
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        
        # Find all LCS strings using backtracking
        def find_all_lcs(i: int, j: int) -> List[str]:
            if i == 0 or j == 0:
                return [""]
            
            if text1[i - 1] == text2[j - 1]:
                # Character matches, include it in all LCS
                sub_lcs = find_all_lcs(i - 1, j - 1)
                return [lcs + text1[i - 1] for lcs in sub_lcs]
            
            result = []
            
            # If coming from top has same value, explore that path
            if dp[i - 1][j] == dp[i][j]:
                result.extend(find_all_lcs(i - 1, j))
            
            # If coming from left has same value, explore that path
            if dp[i][j - 1] == dp[i][j]:
                result.extend(find_all_lcs(i, j - 1))
            
            return list(set(result))  # Remove duplicates
        
        return find_all_lcs(m, n)
    
    def shortest_common_supersequence(self, text1: str, text2: str) -> str:
        """
        Find shortest common supersequence using LCS.
        
        Time Complexity: O(m*n)
        Space Complexity: O(m*n)
        
        Args:
            text1: First string
            text2: Second string
        
        Returns:
            Shortest common supersequence
        """
        m, n = len(text1), len(text2)
        
        # Create DP table for LCS
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        # Fill DP table
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        
        # Build supersequence using backtracking
        result = ""
        i, j = m, n
        
        while i > 0 and j > 0:
            if text1[i - 1] == text2[j - 1]:
                result = text1[i - 1] + result
                i -= 1
                j -= 1
            elif dp[i - 1][j] > dp[i][j - 1]:
                result = text1[i - 1] + result
                i -= 1
            else:
                result = text2[j - 1] + result
                j -= 1
        
        # Add remaining characters
        while i > 0:
            result = text1[i - 1] + result
            i -= 1
        
        while j > 0:
            result = text2[j - 1] + result
            j -= 1
        
        return result
    
    def edit_distance(self, text1: str, text2: str) -> int:
        """
        Calculate edit distance (related to LCS).
        
        Time Complexity: O(m*n)
        Space Complexity: O(m*n)
        
        Args:
            text1: First string
            text2: Second string
        
        Returns:
            Minimum edit distance
        """
        m, n = len(text1), len(text2)
        
        # Create DP table
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        # Initialize base cases
        for i in range(m + 1):
            dp[i][0] = i
        for j in range(n + 1):
            dp[0][j] = j
        
        # Fill DP table
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    dp[i][j] = 1 + min(dp[i - 1][j],      # deletion
                                      dp[i][j - 1],       # insertion
                                      dp[i - 1][j - 1])   # substitution
        
        return dp[m][n]

def analyze_lcs_performance():
    """Analyze performance of different LCS algorithms."""
    import random
    import string
    
    print("LCS PERFORMANCE ANALYSIS")
    print("=" * 30)
    
    solver = LCSSolver()
    
    # Test cases with increasing complexity
    test_cases = [
        (10, 10),   # Short strings
        (20, 20),   # Medium strings
        (50, 50),   # Longer strings
    ]
    
    for len1, len2 in test_cases:
        print(f"\nTesting with strings of length {len1} and {len2}:")
        
        # Generate random strings
        text1 = ''.join(random.choices(string.ascii_lowercase, k=len1))
        text2 = ''.join(random.choices(string.ascii_lowercase, k=len2))
        
        # Test different approaches
        approaches = [
            ("DP (Bottom-up)", lambda: solver.lcs_dp(text1, text2)),
            ("Memoized", lambda: solver.lcs_memoized(text1, text2)),
            ("Space Optimized", lambda: solver.lcs_optimized(text1, text2)),
        ]
        
        # Only test recursive approach for very small cases
        if len1 <= 10 and len2 <= 10:
            approaches.insert(0, ("Recursive", lambda: solver.lcs_recursive(text1, text2)))
        
        for name, func in approaches:
            start_time = time.time()
            result = func()
            end_time = time.time()
            
            lcs_length = result if isinstance(result, int) else result[0]
            print(f"  {name:15}: {end_time - start_time:.4f}s (LCS length: {lcs_length})")

if __name__ == "__main__":
    print("LONGEST COMMON SUBSEQUENCE DEMONSTRATION")
    print("=" * 50)
    
    solver = LCSSolver()
    
    # Sample strings
    text1 = "ABCDGH"
    text2 = "AEDFHR"
    
    print(f"String 1: {text1}")
    print(f"String 2: {text2}")
    
    # Basic LCS Demonstrations
    print("\n1. BASIC LCS ALGORITHMS")
    print("-" * 25)
    
    # Recursive approach
    print("Recursive approach:")
    start_time = time.time()
    lcs_length_recursive = solver.lcs_recursive(text1, text2)
    recursive_time = time.time() - start_time
    print(f"LCS length: {lcs_length_recursive}")
    print(f"Time taken: {recursive_time:.6f} seconds")
    
    # Memoized approach
    print("\nMemoized approach:")
    start_time = time.time()
    lcs_length_memo = solver.lcs_memoized(text1, text2)
    memo_time = time.time() - start_time
    print(f"LCS length: {lcs_length_memo}")
    print(f"Time taken: {memo_time:.6f} seconds")
    
    # Dynamic Programming approach
    print("\nDynamic Programming approach:")
    start_time = time.time()
    lcs_length_dp, lcs_string = solver.lcs_dp(text1, text2)
    dp_time = time.time() - start_time
    print(f"LCS length: {lcs_length_dp}")
    print(f"LCS string: '{lcs_string}'")
    print(f"Time taken: {dp_time:.6f} seconds")
    
    # Space optimized approach
    print("\nSpace Optimized approach:")
    start_time = time.time()
    lcs_length_opt = solver.lcs_optimized(text1, text2)
    opt_time = time.time() - start_time
    print(f"LCS length: {lcs_length_opt}")
    print(f"Time taken: {opt_time:.6f} seconds")
    
    # Advanced LCS Applications
    print("\n2. ADVANCED LCS APPLICATIONS")
    print("-" * 30)
    
    # All LCS subsequences
    print("All longest common subsequences:")
    all_lcs = solver.lcs_all_subsequences(text1, text2)
    for i, lcs in enumerate(all_lcs, 1):
        print(f"  LCS {i}: '{lcs}'")
    
    # Shortest common supersequence
    print(f"\nShortest common supersequence:")
    scs = solver.shortest_common_supersequence(text1, text2)
    print(f"SCS: '{scs}' (length: {len(scs)})")
    
    # Edit distance
    print(f"\nEdit distance between strings:")
    edit_dist = solver.edit_distance(text1, text2)
    print(f"Edit distance: {edit_dist}")
    
    # Multiple strings LCS
    print("\n3. MULTIPLE STRINGS LCS")
    print("-" * 25)
    
    texts = ["ABCD", "ACBD", "ACED"]
    print(f"Strings: {texts}")
    
    multi_lcs_length, multi_lcs_string = solver.lcs_multiple(texts)
    print(f"LCS length: {multi_lcs_length}")
    print(f"LCS string: '{multi_lcs_string}'")
    
    # DNA Sequence Example
    print("\n4. DNA SEQUENCE ANALYSIS")
    print("-" * 25)
    
    dna1 = "AGGTAB"
    dna2 = "GXTXAYB"
    
    print(f"DNA Sequence 1: {dna1}")
    print(f"DNA Sequence 2: {dna2}")
    
    dna_lcs_length, dna_lcs = solver.lcs_dp(dna1, dna2)
    print(f"Common subsequence: '{dna_lcs}' (length: {dna_lcs_length})")
    
    dna_edit_dist = solver.edit_distance(dna1, dna2)
    print(f"Genetic distance: {dna_edit_dist}")
    
    # File Comparison Example
    print("\n5. FILE COMPARISON SIMULATION")
    print("-" * 30)
    
    file1_lines = ["line1", "line2", "line3", "line4", "line5"]
    file2_lines = ["line1", "line2_modified", "line3", "line5", "line6"]
    
    print("File 1 lines:", file1_lines)
    print("File 2 lines:", file2_lines)
    
    # Convert to strings for LCS
    file1_str = "".join(f"L{i}" for i in range(len(file1_lines)))
    file2_str = "".join(f"L{i}" for i in range(len(file2_lines)))
    
    file_lcs_length, file_lcs = solver.lcs_dp(file1_str, file2_str)
    print(f"Common structure length: {file_lcs_length}")
    
    # Practical Examples
    print("\n6. PRACTICAL EXAMPLES")
    print("-" * 22)
    
    examples = [
        ("ABCDEF", "ACBDEF", "String similarity"),
        ("programming", "program", "Word matching"),
        ("ATCGATCG", "ATGCATGC", "DNA analysis"),
        ("version1.2.3", "version1.3.0", "Version comparison")
    ]
    
    for str1, str2, description in examples:
        lcs_len, lcs_str = solver.lcs_dp(str1, str2)
        similarity = (2 * lcs_len) / (len(str1) + len(str2)) * 100
        
        print(f"\n{description}:")
        print(f"  '{str1}' vs '{str2}'")
        print(f"  LCS: '{lcs_str}' (length: {lcs_len})")
        print(f"  Similarity: {similarity:.1f}%")
    
    # Performance Analysis
    print("\n7. PERFORMANCE ANALYSIS")
    print("-" * 25)
    analyze_lcs_performance()
    
    print("\nLCS problem demonstration completed!")
