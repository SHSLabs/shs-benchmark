def format_stats(s):
    """Render a stats dict as 'count=<c> sum=<s> max=<max> min=<min>'."""
    return (
        f"count={s['count']} "
        f"sum={s['sum']} "
        f"max={s['max']} "
        f"min={s['min']}"
    )