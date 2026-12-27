# c09t10_pipeline10 — Pipeline team #10

**Round:** [Round-2](../../../README.md) · **Category:** [c09_multi_agent — Multi-Agent](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Act as a small team with three roles and deliver all of it:
1) PLAN.md listing the three roles (parser, analyzer, reporter) and their responsibilities.
2) parser.py: parse(text) -> list of ints from comma/space separated text (empty -> []).
3) analyzer.py: stats(nums) -> dict count/sum/max/min (max/min None when empty).
4) reporter.py: format_stats(s) -> 'count=<c> sum=<s> max=<max> min=<min>'.
5) main.py: run(text) wiring parse->stats->format_stats.
```

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- `golden/`
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.1 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c09_multi_agent/c09t10_pipeline10/TRACE.md) |
| Claude Code 2.1.355 | 20/20 | [TRACE.md](../../../agents/claude-code/traces/c09_multi_agent/c09t10_pipeline10/TRACE.md) |
