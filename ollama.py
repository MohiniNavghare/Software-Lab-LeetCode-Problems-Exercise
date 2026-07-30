def find_duplicates(input_list):
    """
    Identifies and returns a list of duplicate elements in the given list.
    
    Args:
        input_list (list): The list to check for duplicates.
        
    Returns:
        list: A list containing only the elements that appeared more than once.
    """
    seen = set()
    duplicates = set()
    for item in input_list:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)
    return list(duplicates)

# Example usage:
if __name__ == "__main__":
    sample_list = [1, 2, 3, 1, 4, 5, 2, "apple", "orange", "apple"]
    print(f"Original list: {sample_list}")
    print(f"Duplicate elements: {find_duplicates(sample_list)}")