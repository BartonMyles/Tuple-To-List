def tuple_to_list(t: tuple) -> list:
    """
    Convert a tuple into a list.
    :param t: The input tuple
    :return: A list with the same elements
    """
    if not isinstance(t, tuple):
        raise TypeError("Input must be a tuple")
    return list(t)


# -------------------------------
# Demo / Test
# -------------------------------
if __name__ == "__main__":
    sample_tuple = (10, 20, 30, 40, 50)

    print("Original Tuple:", sample_tuple)
    print("Converted List:", tuple_to_list(sample_tuple))

    # More test cases
    test_cases = [
        (1, 2, 3),
        ("a", "b", "c"),
        (True, False, True),
        ()
    ]

    for case in test_cases:
        print(f"{case} -> {tuple_to_list(case)}")
