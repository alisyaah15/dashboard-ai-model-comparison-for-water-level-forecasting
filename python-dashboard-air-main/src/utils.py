def is_range(value):
    """Helper function to check if the date input is a range (tuple of two dates)"""
    return isinstance(value, tuple) and len(value) == 2
