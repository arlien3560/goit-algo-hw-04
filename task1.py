import timeit
import random
from typing import List


def insertion_sort(arr: List[int]) -> List[int]:
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def merge_sort(arr: List[int]) -> List[int]:
    if len(arr) <= 1:
        return arr.copy()
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)


def merge(left: List[int], right: List[int]) -> List[int]:
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def timsort(arr: List[int]) -> List[int]:
    return sorted(arr)


def generate_test_data(size: int, data_type: str) -> List[int]:
    if data_type == "random":
        return [random.randint(0, size) for _ in range(size)]
    elif data_type == "sorted":
        return list(range(size))
    elif data_type == "reversed":
        return list(range(size, 0, -1))
    elif data_type == "partial":
        arr = list(range(size))
        # Перемішуємо 10% елементів
        for _ in range(size // 10):
            i, j = random.randint(0, size - 1), random.randint(0, size - 1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr


def benchmark(sizes: List[int], data_types: List[str], iterations: int = 5) -> dict:
    """Вимірює час виконання алгоритмів."""
    results = {}
    
    for data_type in data_types:
        results[data_type] = {}
        
        for size in sizes:
            print(f"Тестування: {data_type}, розмір {size}...")
            data = generate_test_data(size, data_type)
            
            results[data_type][size] = {}
            
            # Timsort
            time_timsort = timeit.timeit(lambda: timsort(data), number=iterations) / iterations
            results[data_type][size]["Timsort"] = time_timsort
            
            # Merge Sort
            time_merge = timeit.timeit(lambda: merge_sort(data), number=iterations) / iterations
            results[data_type][size]["Merge Sort"] = time_merge
            
            # Insertion Sort (тільки для малих масивів - після 5000 елементів може бути stack overflow)
            if size <= 5000:
                time_insertion = timeit.timeit(lambda: insertion_sort(data), number=iterations) / iterations
                results[data_type][size]["Insertion Sort"] = time_insertion
            else:
                results[data_type][size]["Insertion Sort"] = None
    
    return results


def print_results(results: dict) -> None:
    for data_type, sizes in results.items():
        print(f"\n{'=' * 70}")
        print(f"Тип даних: {data_type}")
        print(f"{'=' * 70}")
        print(f"{'Розмір':<12} {'Insertion Sort':<18} {'Merge Sort':<18} {'Timsort':<18}")
        print("-" * 70)
        
        for size, times in sizes.items():
            insertion = f"{times['Insertion Sort']:.6f}s" if times['Insertion Sort'] else "N/A (занадто довго)"
            merge = f"{times['Merge Sort']:.6f}s"
            timsort_time = f"{times['Timsort']:.6f}s"
            print(f"{size:<12} {insertion:<18} {merge:<18} {timsort_time:<18}")


def main():
    sizes = [100, 500, 1000, 5000, 10000, 50000]
    data_types = ["random", "sorted", "reversed", "partial"]
    
    print("Порівняння алгоритмів сортування")
    print("=" * 70)
    
    results = benchmark(sizes, data_types)
    print_results(results)


if __name__ == "__main__":
    raise SystemExit(main())