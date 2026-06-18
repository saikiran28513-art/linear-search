def linear_search(data_list, target):
    # Iterate through the list element by element
    for index, element in enumerate(data_list):
        if element == target:
            return index  # Target found, return its position
            
    return -1  # Target not found after checking the whole list

# Example usage
numbers = [10, 50, 30, 70, 80, 20]
target_value = 30

result = linear_search(numbers, target_value)
print(f"Element found at index: {result}")  # Output: 2

        