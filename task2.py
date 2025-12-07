import heapq
from typing import List


def merge_k_lists(lists: List[List[int]]) -> List[int]:
    heap = []
    
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst[0], i, 0))
    
    result = []
    
    while heap:
        value, list_idx, elem_idx = heapq.heappop(heap)
        result.append(value)
        
        if elem_idx + 1 < len(lists[list_idx]):
            next_value = lists[list_idx][elem_idx + 1]
            heapq.heappush(heap, (next_value, list_idx, elem_idx + 1))
    
    return result

def main():
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged_list = merge_k_lists(lists)
    print("Відсортований список:", merged_list)


# Тестування
if __name__ == "__main__":
    raise SystemExit(main())