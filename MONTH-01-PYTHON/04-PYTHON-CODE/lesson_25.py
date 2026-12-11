"""
============================================================
DAY 25 — CONCURRENCY, PARALLELISM AND ASYNC PYTHON
14-MONTH AI SYSTEMS ENGINEERING PROGRAMME

Topics:
1. Concurrency vs Parallelism
2. The GIL
3. Sequential Baseline
4. Threads and Thread Pools
5. Locks and Thread Safety
6. Asyncio Basics
7. Tasks and gather
8. Timeouts
9. Semaphores
10. Async Generators
11. Offloading Blocking Calls
12. Testing Concurrent Code

Author: Abdulsamad Mohamed Hussein
============================================================
"""

import asyncio
import os
import threading
import time
import unittest
from concurrent.futures import ThreadPoolExecutor


# ==========================================================
# SECTION 1: CONCURRENCY VS PARALLELISM
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 1: CONCURRENCY VS PARALLELISM")
print("=" * 65)

print("CPU cores available:", os.cpu_count())
print("Concurrency = dealing with many tasks at once.")
print("Parallelism = doing many tasks at the same time.")
print("The GIL limits parallel execution of Python bytecode in threads.")


# ==========================================================
# SECTION 2: SEQUENTIAL BASELINE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 2: SEQUENTIAL BASELINE")
print("=" * 65)


def io_task(name: str, delay: float = 0.1) -> str:
    time.sleep(delay)
    return f"result-{name}"


start = time.perf_counter()
sequential_results = [io_task(name) for name in "ABC"]
sequential_time = time.perf_counter() - start

print("Results:", sequential_results)
print(f"Sequential time: {sequential_time:.3f}s")


# ==========================================================
# SECTION 3: THREADS AND THREAD POOLS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 3: THREADS AND THREAD POOLS")
print("=" * 65)

start = time.perf_counter()

with ThreadPoolExecutor(max_workers=3) as executor:
    threaded_results = list(executor.map(io_task, "ABC"))

threaded_time = time.perf_counter() - start

print("Results:", threaded_results)
print(f"Threaded time: {threaded_time:.3f}s")
print("Speedup:", round(sequential_time / threaded_time, 2), "x")


# ==========================================================
# SECTION 4: LOCKS AND THREAD SAFETY
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 4: LOCKS AND THREAD SAFETY")
print("=" * 65)

counter = 0
counter_lock = threading.Lock()


def increment_counter(times: int) -> None:
    global counter

    for _ in range(times):
        with counter_lock:
            counter += 1


with ThreadPoolExecutor(max_workers=4) as executor:
    list(executor.map(increment_counter, [2500, 2500, 2500, 2500]))

print("Final counter (expected 10000):", counter)


# ==========================================================
# SECTION 5: ASYNCIO BASICS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 5: ASYNCIO BASICS")
print("=" * 65)


async def async_task(name: str, delay: float = 0.1) -> str:
    await asyncio.sleep(delay)
    return f"async-{name}"


async def run_sequential_async() -> list:
    return [await async_task(name) for name in "ABC"]


async def run_gathered_async() -> list:
    return await asyncio.gather(
        async_task("A"),
        async_task("B"),
        async_task("C"),
    )


start = time.perf_counter()
sequential_async = asyncio.run(run_sequential_async())
sequential_async_time = time.perf_counter() - start

start = time.perf_counter()
gathered_async = asyncio.run(run_gathered_async())
gathered_async_time = time.perf_counter() - start

print("Sequential async:", sequential_async)
print(f"Sequential async time: {sequential_async_time:.3f}s")
print("Gathered async:", gathered_async)
print(f"Gathered async time: {gathered_async_time:.3f}s")


# ==========================================================
# SECTION 6: TASKS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 6: TASKS")
print("=" * 65)


async def task_demo() -> list:
    first = asyncio.create_task(async_task("first", 0.05))
    second = asyncio.create_task(async_task("second", 0.05))

    return [await first, await second]


print("Task results:", asyncio.run(task_demo()))


# ==========================================================
# SECTION 7: TIMEOUTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 7: TIMEOUTS")
print("=" * 65)


async def slow_operation() -> str:
    await asyncio.sleep(0.2)
    return "finished"


async def timeout_demo() -> None:
    try:
        await asyncio.wait_for(slow_operation(), timeout=0.05)
    except asyncio.TimeoutError:
        print("Operation timed out as expected.")


asyncio.run(timeout_demo())


# ==========================================================
# SECTION 8: SEMAPHORES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 8: SEMAPHORES")
print("=" * 65)

active_tasks = 0
maximum_active = 0


async def limited_task(semaphore: asyncio.Semaphore, name: str) -> str:
    global active_tasks, maximum_active

    async with semaphore:
        active_tasks += 1
        maximum_active = max(maximum_active, active_tasks)

        await asyncio.sleep(0.05)

        active_tasks -= 1
        return name


async def semaphore_demo() -> list:
    semaphore = asyncio.Semaphore(2)

    return await asyncio.gather(
        *(limited_task(semaphore, str(index)) for index in range(6))
    )


semaphore_results = asyncio.run(semaphore_demo())

print("Results:", semaphore_results)
print("Maximum concurrent tasks (limit 2):", maximum_active)


# ==========================================================
# SECTION 9: ASYNC GENERATORS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 9: ASYNC GENERATORS")
print("=" * 65)


async def number_stream(limit: int):
    for number in range(limit):
        await asyncio.sleep(0.01)
        yield number


async def consume_stream() -> list:
    return [number async for number in number_stream(5)]


print("Streamed values:", asyncio.run(consume_stream()))


# ==========================================================
# SECTION 10: OFFLOADING BLOCKING CALLS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 10: OFFLOADING BLOCKING CALLS")
print("=" * 65)


def blocking_operation() -> str:
    time.sleep(0.05)
    return "blocking work complete"


async def offload_demo() -> str:
    return await asyncio.to_thread(blocking_operation)


print("Offloaded result:", asyncio.run(offload_demo()))


# ==========================================================
# SECTION 11: CHOOSING A MODEL
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 11: CHOOSING A MODEL")
print("=" * 65)

print("""
Workload                     Recommended Model
---------------------------- -----------------
Many HTTP requests           asyncio
Blocking file or DB calls    threads
Heavy CPU computation        processes
Mixed pipelines              hybrid
""")


# ==========================================================
# SECTION 12: UNIT TESTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 12: UNIT TESTS")
print("=" * 65)


class TestThreads(unittest.TestCase):
    def test_threaded_map(self) -> None:
        with ThreadPoolExecutor(max_workers=4) as executor:
            results = list(executor.map(lambda value: value * value, range(5)))

        self.assertEqual(results, [0, 1, 4, 9, 16])

    def test_locked_counter(self) -> None:
        state = {"value": 0}
        lock = threading.Lock()

        def add(times: int) -> None:
            for _ in range(times):
                with lock:
                    state["value"] += 1

        with ThreadPoolExecutor(max_workers=4) as executor:
            list(executor.map(add, [1000, 1000, 1000, 1000]))

        self.assertEqual(state["value"], 4000)


class TestAsync(unittest.IsolatedAsyncioTestCase):
    async def test_gather_returns_all_results(self) -> None:
        results = await asyncio.gather(
            async_task("A", 0.01),
            async_task("B", 0.01),
        )

        self.assertEqual(results, ["async-A", "async-B"])

    async def test_timeout_raises(self) -> None:
        with self.assertRaises(asyncio.TimeoutError):
            await asyncio.wait_for(async_task("slow", 0.2), timeout=0.01)

    async def test_semaphore_limits_concurrency(self) -> None:
        semaphore = asyncio.Semaphore(2)
        state = {"active": 0, "maximum": 0}

        async def worker() -> None:
            async with semaphore:
                state["active"] += 1
                state["maximum"] = max(state["maximum"], state["active"])
                await asyncio.sleep(0.01)
                state["active"] -= 1

        await asyncio.gather(*(worker() for _ in range(8)))

        self.assertLessEqual(state["maximum"], 2)

    async def test_async_generator(self) -> None:
        values = [number async for number in number_stream(4)]

        self.assertEqual(values, [0, 1, 2, 3])


thread_result = unittest.TextTestRunner(verbosity=1).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestThreads)
)

async_result = unittest.TextTestRunner(verbosity=1).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestAsync)
)

print(f"TestThreads: {thread_result.testsRun} tests, "
      f"failures={len(thread_result.failures)}, "
      f"errors={len(thread_result.errors)}")

print(f"TestAsync: {async_result.testsRun} tests, "
      f"failures={len(async_result.failures)}, "
      f"errors={len(async_result.errors)}")


# ==========================================================
# SECTION 13: KNOWLEDGE CHECK
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 13: KNOWLEDGE CHECK")
print("=" * 65)


questions = [
    (
        "What is the difference between concurrency and parallelism?",
        "Concurrency overlaps tasks; parallelism runs them simultaneously."
    ),
    (
        "What does the GIL prevent?",
        "Parallel execution of Python bytecode across threads."
    ),
    (
        "When are threads the right choice?",
        "For I/O-bound waiting such as network or disk access."
    ),
    (
        "When are processes the right choice?",
        "For CPU-bound computation across multiple cores."
    ),
    (
        "What is a race condition?",
        "A bug whose result depends on task timing."
    ),
    (
        "Why are queues safer than shared variables?",
        "They communicate data with built-in synchronisation."
    ),
    (
        "What is a coroutine?",
        "A function that can pause at await and resume later."
    ),
    (
        "What does await do?",
        "It yields control while waiting for a result."
    ),
    (
        "What does gather do?",
        "It runs multiple coroutines concurrently and collects results."
    ),
    (
        "What happens if you block the event loop?",
        "All async tasks stall until the blocking call finishes."
    ),
    (
        "Why is the __main__ guard needed for processes?",
        "To stop child processes from re-running the program."
    ),
    (
        "How do we test async code?",
        "With IsolatedAsyncioTestCase or asyncio.run inside tests."
    ),
]

for number, (question, answer) in enumerate(questions, 1):
    print(f"\n{number}. {question}")
    print("Answer:", answer)


# ==========================================================
# SECTION 14: FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 65)

print("DAY 25 — CONCURRENCY AND ASYNC COMPLETED")

print("=" * 65)

print("""
Today we studied:

1. Concurrency vs Parallelism
2. The GIL
3. I/O-Bound vs CPU-Bound
4. Threads
5. Thread Pools
6. Locks and Thread Safety
7. Race Conditions
8. Queues
9. Processes
10. Process Pools
11. Coroutines
12. The Event Loop
13. async and await
14. Tasks
15. gather
16. Timeouts
17. Semaphores
18. Async Queues
19. Async Generators
20. Offloading Blocking Calls
21. Testing Concurrent Code

NEXT:
DAY 26 — WORKING WITH APIS, HTTP
AND EXTERNAL SERVICES IN PYTHON.
""")

print("=" * 65)
