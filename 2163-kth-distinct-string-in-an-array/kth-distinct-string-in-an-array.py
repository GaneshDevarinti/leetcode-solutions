from collections import Counter
from typing import List


class Solution:

  def kthDistinct(self, arr: List[str], k: int) -> str:
    # Step 1: Count occurrences of each string
    counts = Counter(arr)

    # Step 2: Iterate through the array in order to find the kth distinct string
    for s in arr:
      if counts[s] == 1:
        k -= 1
        if k == 0:
          return s

    # Step 3: Fewer than k distinct strings exist
    return ""
