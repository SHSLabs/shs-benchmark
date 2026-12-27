# c01t04_fizzbuzz_range — Implement fizzbuzz(n)

**Round:** [Round-2](../../../README.md) · **Category:** [c01_code_generation — Code Generation](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Create solution.py in the current directory implementing exactly:

fizzbuzz(n)

Return list for 1..n: 'Fizz' if divisible by 3, 'Buzz' by 5, 'FizzBuzz' by both, else the number as string. n<1 returns [].

Only solution.py is needed. Make sure it imports cleanly with no side effects.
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
| SHS-Code v4.4.1 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c01_code_generation/c01t04_fizzbuzz_range/TRACE.md) |
| Claude Code 2.1.355 | 20/20 | [TRACE.md](../../../agents/claude-code/traces/c01_code_generation/c01t04_fizzbuzz_range/TRACE.md) |
