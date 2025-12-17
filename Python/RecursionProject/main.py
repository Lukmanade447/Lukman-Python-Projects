def reverse_list(lst, left=0, right=None):
    if right is None:
        right = len(lst) - 1

    if left >= right:
        return  # Base case: when the pointers meet or cross

    # Swap elements at left and right indices
    lst[left], lst[right] = lst[right], lst[left]

    # Recursive call to continue swapping inward
    reverse_list(lst, left + 1, right - 1)

# Example usage
my_list = [1, 2, 3, 4, 5]
reverse_list(my_list)
print(my_list)  # Output: [5, 4, 3, 2, 1]