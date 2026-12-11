<div align="center">

<img src="https://img.shields.io/badge/AI_SYSTEMS_ENGINEERING-DAY_25-2563EB?style=for-the-badge&logo=python&logoColor=white" />

# ⚡ DAY 25 — CONCURRENCY, PARALLELISM AND ASYNC PYTHON

### THREADS · PROCESSES · ASYNCIO · GIL · EVENT LOOP

<img src="https://img.shields.io/badge/PYTHON-CONCURRENCY-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/SOFTWARE_ENGINEERING-PARALLELISM-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH_01-DAY_25-16A34A?style=for-the-badge" />

<br>

**DO MANY THINGS · WAIT EFFICIENTLY · USE EVERY CORE**

*Moving from one-thing-at-a-time
to systems that overlap work safely.*

</div>

---

# 📚 TABLE OF CONTENTS

1. Learning Objectives
2. Why Concurrency Matters
3. Concurrency vs Parallelism
4. The Global Interpreter Lock
5. When the GIL Matters
6. I/O-Bound vs CPU-Bound
7. Choosing a Model
8. Threads Overview
9. Creating Threads
10. Thread Pools
11. Thread Safety
12. Locks
13. Race Conditions
14. Queues
15. Processes Overview
16. Process Pools
17. Inter-Process Communication
18. Shared State Risks
19. Async Overview
20. Coroutines
21. The Event Loop
22. `async` and `await`
23. Running Async Code
24. Tasks
25. `gather`
26. Timeouts
27. Semaphores
28. Async Queues
29. Async Generators
30. Blocking Calls in Async
31. Mixing Sync and Async
32. Error Handling in Concurrency
33. Cancellation
34. Debugging Concurrency
35. Testing Concurrency
36. Performance Measurement
37. Common Mistakes
38. Best Practices
39. Practical Project — Concurrent Data Fetcher
40. Exercises
41. Assessment
42. Revision Notes
43. Connection to AI Engineering
44. Completion Checklist

---

# 01. 🎯 LEARNING OBJECTIVES

Welcome to Day 25.

So far, our programs do one thing at a time.

Real systems must handle many tasks:

- Many users.
- Many API calls.
- Many files.
- Many model requests.

Today we learn the three Python concurrency models.

## Learning Outcomes

By the end of this lesson, we should be able to:

- Distinguish concurrency from parallelism.
- Explain the GIL.
- Identify I/O-bound and CPU-bound work.
- Create and manage threads.
- Use `ThreadPoolExecutor`.
- Protect shared state with locks.
- Understand race conditions.
- Use `ProcessPoolExecutor` for CPU work.
- Write coroutines with `async` / `await`.
- Run async programs with `asyncio`.
- Create tasks and gather results.
- Apply timeouts and semaphores.
- Test concurrent code.
- Choose the right model.

## Engineering Objectives

The objective is not to make everything concurrent.

The objective is to:

- Overlap waiting.
- Use cores when useful.
- Avoid shared-state bugs.
- Keep programs predictable.

Concurrency is a tool, not a default.

---

# 02. 🧠 WHY CONCURRENCY MATTERS

A program that waits wastes time.

## Sequential Example

```text
request A (2s) → request B (2s) → request C (2s) = 6s
```

## Concurrent Example

```text
request A ┐
request B ├→ all waiting at once = 2s
request C ┘
```

## Where It Helps

- Network requests.
- File I/O.
- Database queries.
- Multiple users.
- Data pipelines.

Concurrency turns waiting into useful time.

---

# 03. 🔀 CONCURRENCY VS PARALLELISM

These terms are not the same.

## Concurrency

Multiple tasks make progress by interleaving.

```text
Task A ─┐  ┌───┐
Task B ─┼──┘   └──
```

## Parallelism

Multiple tasks run at the same instant on different cores.

```text
Core 1: Task A ───────
Core 2: Task B ───────
```

## Summary

| Term | Meaning |
|---|---|
| Concurrency | Dealing with many tasks at once |
| Parallelism | Doing many tasks at once |

Concurrency is about structure.
Parallelism is about execution.

---

# 04. 🧱 THE GLOBAL INTERPRETER LOCK

CPython uses a Global Interpreter Lock (GIL).

Only one thread executes Python bytecode at a time.

## Consequences

- Threads do not run Python code in parallel.
- Threads still overlap I/O waiting.
- CPU-bound threads gain little.

## Why It Exists

The GIL simplifies memory management
and protects internal interpreter state.

## Modern Note

Some Python builds and future versions
reduce or remove the GIL, but the model
of choosing threads vs processes remains.

---

# 05. 📌 WHEN THE GIL MATTERS

## Threads Are Good For

- Network calls.
- Disk access.
- Database queries.
- Waiting on external services.

## Threads Are Weak For

- Heavy computation.
- Image processing loops.
- Large numerical workloads in pure Python.

## Processes Are Good For

- CPU-bound computation.
- Using multiple cores.
- Isolated memory.

## Rule

Threads for waiting.
Processes for computing.

---

# 06. 🧮 I/O-BOUND VS CPU-BOUND

## I/O-Bound

The program spends time waiting.

Examples:

- HTTP requests.
- Reading files.
- Database queries.

Best tools:

- Threads.
- `asyncio`.

## CPU-Bound

The program spends time computing.

Examples:

- Matrix operations.
- Image processing.
- Simulation.

Best tools:

- Processes.
- Compiled libraries such as NumPy.

## Diagnose Before Choosing

Measure where time is actually spent.

---

# 07. 🧭 CHOOSING A MODEL

| Workload | Best Model |
|---|---|
| Many HTTP requests | `asyncio` |
| Blocking file or DB calls | Threads |
| Heavy CPU work | Processes |
| Mixed workloads | Hybrid |

## Decision Flow

```text
Is it waiting?       → threads or asyncio
Is it computing?     → processes
Is it both?          → separate the stages
```

There is no universal best choice.

---

# 08. 🧵 THREADS OVERVIEW

A thread is an independent flow of execution
inside one process.

```python
import threading
```

## Properties

- Share memory.
- Lightweight to start.
- Limited by the GIL for Python code.
- Require care with shared state.

Threads are ideal for overlapping blocking I/O.

---

# 09. 🧵 CREATING THREADS

```python
import threading
import time


def fetch(name: str) -> None:
    print("Start", name)
    time.sleep(0.1)
    print("Done", name)


thread = threading.Thread(target=fetch, args=("A",))
thread.start()
thread.join()
```

## Methods

| Method | Purpose |
|---|---|
| `start()` | Begin execution |
| `join()` | Wait for completion |
| `is_alive()` | Check status |

`join()` is how we synchronise completion.

---

# 10. 🏊 THREAD POOLS

Managing threads manually is error-prone.

Use a pool.

```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(fetch, ["A", "B", "C"]))
```

## Benefits

- Automatic thread reuse.
- Bounded concurrency.
- Simple result collection.
- Built-in exception propagation.

`ThreadPoolExecutor` is the practical default.

---

# 11. 🛡️ THREAD SAFETY

Threads share memory.

Shared mutable state can break.

## Unsafe Example

```python
counter = 0


def increment() -> None:
    global counter

    for _ in range(100000):
        counter += 1
```

Two threads may read the same value
and overwrite each other's updates.

## Safe When

- Data is immutable.
- Each thread has its own data.
- Access is protected by a lock.

---

# 12. 🔒 LOCKS

A lock allows one thread at a time.

```python
import threading

lock = threading.Lock()
counter = 0


def increment() -> None:
    global counter

    for _ in range(100000):
        with lock:
            counter += 1
```

## Notes

- Always release with `with`.
- Keep locked sections small.
- Avoid nested locks when possible.

Locks prevent races but can reduce speed.

---

# 13. 🏁 RACE CONDITIONS

A race condition occurs when results depend
on timing.

```python
if balance >= amount:
    balance -= amount
```

Two threads can both pass the check.

## Symptoms

- Intermittent failures.
- Wrong totals.
- Data corruption.
- Bugs that disappear when debugging.

## Prevention

- Locks.
- Atomic operations.
- Immutable data.
- Message passing.

Race conditions are design problems.

---

# 14. 📥 QUEUES

Queues are thread-safe communication channels.

```python
import queue

work = queue.Queue()

work.put("task")

item = work.get()
```

## Benefits

- Safe producer-consumer patterns.
- Natural backpressure.
- Decoupled stages.

```python
work.task_done()
work.join()
```

Queues are safer than shared variables.

---

# 15. 🧬 PROCESSES OVERVIEW

A process has its own memory and interpreter.

```python
import multiprocessing
```

## Properties

- True parallelism on multiple cores.
- Separate memory space.
- Higher startup cost.
- Data must be serialised between processes.

Processes are ideal for CPU-bound work.

---

# 16. 🏭 PROCESS POOLS

```python
from concurrent.futures import ProcessPoolExecutor


def square(value: int) -> int:
    return value * value


if __name__ == "__main__":
    with ProcessPoolExecutor() as executor:
        results = list(executor.map(square, range(10)))

    print(results)
```

## Important

Always guard process code with:

```python
if __name__ == "__main__":
```

Without it, child processes may re-run
the whole program on Windows.

---

# 17. 📡 INTER-PROCESS COMMUNICATION

Processes cannot share memory directly.

## Mechanisms

| Mechanism | Use |
|---|---|
| Pipes | Simple streams |
| Queues | Task distribution |
| Shared memory | Large arrays |
| Manager | Shared objects |

## Cost

Data is serialised.

Large objects are expensive to transfer.

Prefer coarse-grained tasks.

---

# 18. ⚠️ SHARED STATE RISKS

Even with locks, shared state is fragile.

## Prefer

- Message passing.
- Immutable data.
- Database transactions.
- Per-task state.

## Avoid

- Global mutable state.
- Unprotected counters.
- Complex lock hierarchies.

If state must be shared, protect it explicitly.

---

# 19. 🌊 ASYNC OVERVIEW

`asyncio` provides cooperative concurrency.

One thread, many tasks.

## Model

```text
Task A → await → Task B → await → Task A
```

Tasks yield control only at `await` points.

## Benefits

- Very low overhead per task.
- Excellent for many network calls.
- No thread-safety problems inside one loop.

## Limitation

Blocking calls stop the entire loop.

---

# 20. 🌀 COROUTINES

A coroutine is defined with `async def`.

```python
async def fetch(name: str) -> str:
    return f"data from {name}"
```

## Calling

```python
coroutine = fetch("A")
```

This creates a coroutine object.
It does not run until awaited.

Coroutines are the building blocks of async.

---

# 21. 🔄 THE EVENT LOOP

The event loop schedules coroutines.

```python
import asyncio

asyncio.run(main())
```

## Responsibilities

- Run coroutines.
- Resume them at `await`.
- Manage tasks and callbacks.
- Handle I/O events.

## Rule

One event loop per thread.

Do not block it.

---

# 22. ⏳ `ASYNC` AND `AWAIT`

```python
import asyncio


async def task(name: str) -> None:
    print("Start", name)

    await asyncio.sleep(0.1)

    print("Done", name)


async def main() -> None:
    await asyncio.gather(
        task("A"),
        task("B"),
        task("C"),
    )


asyncio.run(main())
```

## Key Idea

`await` yields control while waiting.

Other tasks run during that wait.

---

# 23. ▶️ RUNNING ASYNC CODE

```python
asyncio.run(main())
```

## Notes

- Creates an event loop.
- Runs the coroutine.
- Closes the loop.
- Should be called once per program entry.

Inside an existing loop, use tasks instead.

---

# 24. 📋 TASKS

A task schedules a coroutine immediately.

```python
async def main() -> None:
    first = asyncio.create_task(task("A"))
    second = asyncio.create_task(task("B"))

    await first
    await second
```

## Difference

| Form | Behaviour |
|---|---|
| `await coroutine` | Runs to completion |
| `create_task(coroutine)` | Schedules concurrently |

Tasks enable overlapping work.

---

# 25. 🤝 `GATHER`

`gather` waits for many coroutines.

```python
results = await asyncio.gather(
    fetch("A"),
    fetch("B"),
    fetch("C"),
)
```

## Options

- `return_exceptions=True` collects errors.
- Results keep input order.

`gather` is the standard fan-out tool.

---

# 26. ⏱️ TIMEOUTS

```python
try:
    result = await asyncio.wait_for(fetch("slow"), timeout=1.0)
except asyncio.TimeoutError:
    print("Request timed out")
```

## Why

- Prevent hangs.
- Protect resources.
- Fail predictably.

Every external call should have a timeout.

---

# 27. 🚦 SEMAPHORES

A semaphore limits concurrency.

```python
semaphore = asyncio.Semaphore(5)


async def limited(name: str) -> None:
    async with semaphore:
        await fetch(name)
```

## Use Cases

- API rate limits.
- Database connection pools.
- GPU memory limits.

Semaphores protect external resources.

---

# 28. 📥 ASYNC QUEUES

```python
queue = asyncio.Queue()

await queue.put("task")
item = await queue.get()
```

## Producer-Consumer

```python
async def producer():
    for number in range(5):
        await queue.put(number)


async def consumer():
    while True:
        item = await queue.get()
        ...
        queue.task_done()
```

Async queues coordinate tasks safely.

---

# 29. 🌊 ASYNC GENERATORS

```python
async def numbers():
    for number in range(5):
        await asyncio.sleep(0.01)
        yield number
```

Consume with:

```python
async for number in numbers():
    print(number)
```

Useful for streaming model tokens
or paginated API results.

---

# 30. 🚫 BLOCKING CALLS IN ASYNC

Blocking calls freeze the event loop.

## Bad

```python
async def bad():
    time.sleep(1)       # blocks everything
    requests.get(url)   # blocks everything
```

## Good

```python
async def good():
    await asyncio.sleep(1)
    await asyncio.to_thread(requests.get, url)
```

## Alternatives

- Async libraries.
- `asyncio.to_thread`.
- Executor pools.

Never block the loop.

---

# 31. 🔀 MIXING SYNC AND ASYNC

## Async Calling Sync

```python
result = await asyncio.to_thread(blocking_function)
```

## Sync Calling Async

```python
asyncio.run(async_function())
```

## Guidance

- Keep async code async.
- Offload blocking work.
- Avoid nested event loops.

Mixing requires deliberate boundaries.

---

# 32. 🚨 ERROR HANDLING IN CONCURRENCY

## Threads

Exceptions are captured by futures.

```python
future = executor.submit(work)

try:
    result = future.result()
except Exception as error:
    print("Task failed:", error)
```

## Async

Exceptions propagate through `await`.

```python
try:
    await task
except Exception as error:
    print("Task failed:", error)
```

## Rule

Every concurrent task must report failures.

---

# 33. 🛑 CANCELLATION

## Threads

Cooperative cancellation is manual.

Use an event flag.

```python
stop = threading.Event()
```

## Async

```python
task = asyncio.create_task(work())

task.cancel()
```

## Notes

- Cancellation is cooperative.
- Clean up with `finally`.
- Do not leave dangling tasks.

---

# 34. 🐞 DEBUGGING CONCURRENCY

## Challenges

- Bugs depend on timing.
- Logs interleave.
- Failures are intermittent.

## Techniques

- Add unique task identifiers to logs.
- Reduce concurrency to reproduce.
- Use timeouts to avoid hangs.
- Test with many iterations.
- Inspect thread stacks.

Concurrency bugs require discipline.

---

# 35. 🧪 TESTING CONCURRENCY

## Threads

```python
class TestThreads(unittest.TestCase):
    def test_parallel_sum(self) -> None:
        with ThreadPoolExecutor(max_workers=4) as executor:
            results = list(executor.map(square, range(5)))

        self.assertEqual(results, [0, 1, 4, 9, 16])
```

## Async

```python
class TestAsync(unittest.IsolatedAsyncioTestCase):
    async def test_gather(self) -> None:
        results = await asyncio.gather(fetch("A"), fetch("B"))

        self.assertEqual(len(results), 2)
```

Test results, not timing.

---

# 36. 📊 PERFORMANCE MEASUREMENT

```python
import time

start = time.perf_counter()
run_workload()
elapsed = time.perf_counter() - start

print(f"{elapsed:.4f}s")
```

## Compare

- Sequential.
- Threaded.
- Async.
- Process-based.

## Rule

Measure. Do not assume concurrency is faster.

---

# 37. ⚠️ COMMON MISTAKES

| Mistake | Consequence |
|---|---|
| Using threads for CPU work | No speedup |
| Blocking the event loop | Everything stalls |
| Unprotected shared state | Race conditions |
| Missing `join()` | Premature exit |
| No timeouts | Hangs |
| Unlimited concurrency | Resource exhaustion |
| Missing `__main__` guard | Process spawn loops |
| Swallowing task errors | Silent failures |

Most concurrency bugs are avoidable by design.

---

# 38. ✅ BEST PRACTICES

- Prefer pools over manual threads.
- Bound concurrency.
- Use timeouts everywhere.
- Keep shared state minimal.
- Use queues for communication.
- Log with task identifiers.
- Test with repetition.
- Measure before optimising.

Concurrency should be explicit and controlled.

---

# 39. 🏗️ PRACTICAL PROJECT — CONCURRENT DATA FETCHER

## Goal

Fetch many records concurrently and process them.

## Requirements

1. Simulate 10 slow fetches.
2. Run them sequentially and measure.
3. Run them with threads and measure.
4. Run them with `asyncio` and measure.
5. Limit concurrency with a semaphore.
6. Add per-fetch timeouts.
7. Collect and validate results.
8. Handle failures per task.

## Acceptance Criteria

- Threaded and async versions are faster.
- Concurrency is bounded.
- Timeouts are enforced.
- Failures do not stop other tasks.

---

# 40. 🏋️ EXERCISES

## Exercise 1

Create and join a thread.

## Exercise 2

Use `ThreadPoolExecutor.map`.

## Exercise 3

Protect a counter with a lock.

## Exercise 4

Build a producer-consumer queue.

## Exercise 5

Square numbers with `ProcessPoolExecutor`.

## Exercise 6

Write and run a coroutine.

## Exercise 7

Gather three async tasks.

## Exercise 8

Add a timeout to an async call.

## Exercise 9

Limit concurrency with a semaphore.

## Exercise 10

Compare sequential and concurrent timings.

---

# 41. 📊 ASSESSMENT

Answer the following.

1. What is the difference between concurrency and parallelism?
2. What does the GIL prevent?
3. When are threads the right choice?
4. When are processes the right choice?
5. What is a race condition?
6. How do locks help?
7. Why are queues safer than shared variables?
8. What is a coroutine?
9. What does `await` do?
10. What does `gather` do?
11. Why are timeouts essential?
12. What happens if you block the event loop?
13. Why is `if __name__ == "__main__"` needed for processes?
14. How do we test async code?

## Self-Assessment

| Skill | Rating (1–10) |
|---|---|
| Concurrency concepts | |
| Threads | |
| Thread pools | |
| Locks | |
| Processes | |
| asyncio | |
| Tasks and gather | |
| Timeouts | |
| Testing | |

---

# 42. 📝 REVISION NOTES

## Key Ideas

- Concurrency overlaps waiting.
- Parallelism uses multiple cores.
- The GIL limits threaded Python code.
- Threads for I/O, processes for CPU.
- Async is single-threaded cooperative concurrency.
- Never block the event loop.
- Bound concurrency and use timeouts.
- Protect shared state.

## Quick Reference

```text
threading.Thread        → basic thread
ThreadPoolExecutor      → thread pool
ProcessPoolExecutor     → process pool
threading.Lock          → mutual exclusion
queue.Queue             → thread-safe queue
async def / await       → coroutines
asyncio.run             → start the loop
asyncio.gather          → run many coroutines
asyncio.wait_for        → timeout
asyncio.Semaphore       → limit concurrency
asyncio.to_thread       → offload blocking calls
```

---

# 43. 🤖 CONNECTION TO AI ENGINEERING

Concurrency is everywhere in AI systems.

| Task | Model |
|---|---|
| Calling LLM APIs | `asyncio` |
| Embedding many documents | `asyncio` + semaphore |
| Batch inference | Threads or async |
| Data preprocessing | Processes |
| Vector database queries | Threads or async |
| Serving many users | Async web framework |
| Token streaming | Async generators |
| Parallel evaluation | `gather` with limits |

## Key Insight

An AI pipeline's throughput is often limited
by I/O waiting, not computation.

Async programming is a core AI engineering skill.

---

# 44. ✅ COMPLETION CHECKLIST

- [ ] I can explain concurrency and parallelism.
- [ ] I understand the GIL.
- [ ] I can identify I/O-bound and CPU-bound work.
- [ ] I can create threads and join them.
- [ ] I can use `ThreadPoolExecutor`.
- [ ] I can protect shared state with locks.
- [ ] I understand race conditions.
- [ ] I can use `ProcessPoolExecutor`.
- [ ] I can write coroutines.
- [ ] I can run async programs.
- [ ] I can create tasks and gather results.
- [ ] I can apply timeouts.
- [ ] I can limit concurrency with semaphores.
- [ ] I can test concurrent code.
- [ ] I can choose the right model.

---

<div align="center">

# OVERLAP WAITING. USE CORES. STAY SAFE.

### Day 25 — Concurrency, Parallelism and Async Python

*Fast software is not always busy.
Often, it is simply waiting well.*

</div>
