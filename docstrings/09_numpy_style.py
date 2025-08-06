def sqrt(x):
    """
    Compute the square root of a number.

    Parameters
    ----------
    x : float
        A number greater than or equal to 0.

    Returns
    -------
    float
        The square root of x.
    """
    if x < 0:
        raise ValueError("Cannot compute square root of negative number.")
    return x ** 0.5
