"""Reporter role: render a stats dict as a single report line."""


def format_stats(s):
    """Format a stats dict as 'count=<c> sum=<s> max=<max> min=<min>'."""
    return (
        f"count={s['count']} sum={s['sum']} "
        f"max={s['max']} min={s['min']}"
    )
