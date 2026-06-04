class FilterError(Exception):
    """
    An exception to throw when an attempt is made to filter on an
    unavailable attribute.
    """
    pass


class FilterIndexRefused(FilterError):
    """
    A filter index has refused to satisfy a filter with its index.
    """
    pass