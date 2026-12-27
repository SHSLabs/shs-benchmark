#!/usr/bin/env python
"""OpenHands SDK headless runner for SHS Benchmark Round 2 (SDK 1.73.1).

Usage: oh_run.py --task-dir DIR --prompt-file FILE [--prompt-file2 FILE] --max-iterations N
Writes agent_events.jsonl + agent_output.txt + agent_meta.json into DIR.
Model: qwen/qwen4-35b-a3b via NVIDIA NIM; key from env NVIDIA_API_KEY only.
"""
import argparse, json, os, sys, time, datetime

p = argparse.ArgumentParser()
p.add_argument("--task-dir", required=True)
p.add_argument("--prompt-file", required=True)
p.add_argument("--prompt-file2", default=None, help="second turn prompt (same conversation — memory retention)")
p.add_argument("--max-iterations", type=int, default=30)
args = p.parse_args()

os.chdir(args.task_dir)
os.environ.setdefault("OPENHANDS_SUPPRESS_BANNER", "1")
prompt = open(args.prompt_file).read()

t0 = time.time()
meta = {"agent": "openhands", "version": "SDK 1.73.1", "started": datetime.datetime.now().isoformat()}
events_f = open(os.path.join(args.task_dir, "agent_events.jsonl"), "w")


def log_ev(obj):
    events_f.write(json.dumps(obj, default=str) + "\n")
    events_f.flush()


from openhands.sdk import LLM, Agent, Conversation, Message, TextContent
from openhands.sdk.event import MessageEvent, ActionEvent, ObservationEvent
from openhands.sdk.tool.defaults import default_tool_specs
# Importing openhands.tools registers the environment tool implementations
# (terminal, file_editor, task_tracker, ...) into the SDK tool registry.
# Without this, default_tool_specs() returns specs that resolve_tool() cannot
# find -> "ToolDefinition 'terminal' is not registered".
import openhands.tools  # noqa: F401

api_key = os.environ["NVIDIA_API_KEY"]
llm = LLM(model=f"openai/qwen/qwen4-35b-a3b",
          base_url="https://integrate.api.nvidia.com/v1",
          api_key=api_key, usage_id="bench-oh", temperature=0.0,
          num_retries=6, retry_min_wait=2, retry_max_wait=60,
          timeout=600, max_output_tokens=8192)
tools = default_tool_specs(enable_browser=False)
agent = Agent(llm=llm, tools=tools)


def callback(ev):
    try:
        if isinstance(ev, ActionEvent):
            detail = json.dumps({"tool": type(ev.action).__name__,
                                 "params": str(getattr(ev.action, "parsed_args", getattr(ev.action, "args", "")))[:600]})
        else:
            detail = str(getattr(ev, "llm_message", "") or ev)[:1200]
        log_ev({"type": type(ev).__name__, "t": round(time.time() - t0, 2), "detail": detail})
    except Exception:
        pass


conv = Conversation(agent=agent, workspace=args.task_dir,
                    max_iteration_per_run=args.max_iterations,
                    callbacks=[callback])

final = {"text": None}


def on_message(ev):
    if isinstance(ev, MessageEvent) and ev.role == "assistant" and ev.content:
        txt = "\n".join(c.text for c in ev.content if isinstance(c, TextContent))
        if txt.strip():
            final["text"] = txt


def _status():
    st = getattr(getattr(conv, "state", None), "execution_status", None)
    if st is None:
        return "unknown"
    # ConversationExecutionStatus is an enum; str() yields the class name.
    return getattr(st, "value", str(st))


try:
    conv.send_message(Message(role="user", content=[TextContent(text=prompt)]))
    conv.run()
    meta["status"] = _status()
    if args.prompt_file2:
        p2 = open(args.prompt_file2).read()
        final["text"] = None
        meta["turn2_started"] = datetime.datetime.now().isoformat()
        conv.send_message(Message(role="user", content=[TextContent(text=p2)]))
        conv.run()
        meta["status"] = _status()
except Exception as e:
    meta["status"] = "error"
    meta["error"] = str(e)[:2000]
    log_ev({"type": "RUNTIME_ERROR", "error": str(e)[:2000]})

dur = round(time.time() - t0, 1)
meta["duration_s"] = dur
meta["conversation_id"] = str(getattr(conv, "id", ""))
try:
    metrics = conv.state.stats.get_combined_metrics()
    acc = metrics.accumulated_token_usage
    if acc is not None:
        meta["tokens"] = {"input": getattr(acc, "prompt_tokens", 0) or 0,
                          "output": getattr(acc, "completion_tokens", 0) or 0}
except Exception:
    pass

events_f.close()
with open(os.path.join(args.task_dir, "agent_output.txt"), "w") as f:
    f.write(final["text"] or "[no final assistant message captured]")
with open(os.path.join(args.task_dir, "agent_meta.json"), "w") as f:
    json.dump(meta, f, indent=2)
print(json.dumps(meta))
sys.exit(0 if meta.get("status") in ("finished", "idle", "completed") and "error" not in meta else 3)