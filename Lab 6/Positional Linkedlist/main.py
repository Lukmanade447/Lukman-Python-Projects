def sort_positional_list(lst, start_node=None, end_node=None):
    if len(lst) < 2:
        return  # No need to sort if the list has 0 or 1 element

    if start_node is None:
        start_node = lst.first()  # Set to the first node if not provided
    if end_node is None:
        end_node = lst.last()  # Set to the last node if not provided

    if start_node is None or end_node is None:
        return  # Return if the list is empty

    current_node = lst.after(start_node)  # Start sorting from the second node

    while current_node is not None and current_node != lst.after(end_node):
        current_value = current_node.data()  # Store the current node's value
        previous_node = lst.before(current_node)  # Get the node before the current node

        # Shift nodes to the right until the correct position for current_value is found
        while previous_node is not None and previous_node.data() > current_value:
            lst.add_after(lst.before(previous_node), previous_node.data())  # Insert shifted value
            lst.delete(previous_node)  # Remove old node
            previous_node = lst.before(lst.before(current_node))  # Move to the previous node

        # Insert the current_value in the correct position
        if previous_node is None:
            lst.add_first(current_value)  # Insert at the beginning
            lst.delete(current_node)  # Remove the original node
        else:
            lst.add_after(previous_node, current_value)  # Insert after the correct position
            lst.delete(current_node)  # Remove the original node

        current_node = lst.after(current_node)  # Move to the next node