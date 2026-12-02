def selection_sort(numbers):
    for i in range(len(numbers)):
        min_idx = i
        for j in range(i + 1, len(numbers)):
            if numbers[j] < numbers[min_idx]:
                min_idx = j
        numbers[i], numbers[min_idx] = numbers[min_idx], numbers[i]
    return numbers

if __name__ == "__main__":
    numbers = list(map(int, input("Enter integer number with space: ").split()))
    print("Sorted number is", selection_sort(numbers))