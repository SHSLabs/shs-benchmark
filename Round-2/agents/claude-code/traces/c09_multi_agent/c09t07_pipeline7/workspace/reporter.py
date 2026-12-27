def format_stats(s):
    """Render a stats dict as 'count=<c> sum=<s> max=<max> min=<min>'."""
    return f"count={s['count']} sum={s['sum']} max={s['max']} min={s['min']}"