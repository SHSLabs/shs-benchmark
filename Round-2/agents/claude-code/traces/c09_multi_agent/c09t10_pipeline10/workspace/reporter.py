def format_stats(s):
    return "count={} sum={} max={} min={}".format(
        s["count"], s["sum"], s["max"], s["min"]
    )