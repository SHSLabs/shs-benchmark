"""Reporter role: render a stats dict as a formatted string."""


def format_stats(s):
    """Format a stats dict as 'count=<c> sum=<s> max=<max> min=<min>'."""
    return "count={} sum={} max={} min={}".format(
        s["count"], s["sum"], s["max"], s["min"]
    )