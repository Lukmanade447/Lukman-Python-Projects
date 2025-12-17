def reverse_list(lst, start=0, end=None):
    if end is None:
        end = len(lst) - 1

    if start >= end:
        return

    # Swap elements at start and end indices

    lst[start], lst[end] = lst[end], lst[start]

    # Recursive call moving towards the middle

    reverse_list(lst, start + 1, end - 1)


# Example usage

lst = [25, 26, 27, 28, 29, 30]

reverse_list(lst)

print(lst)  # Output: [30, 29, 28, 27, 26, 25]
