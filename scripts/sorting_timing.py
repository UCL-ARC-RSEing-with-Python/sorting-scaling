import argparse
import timeit
from collections.abc import Callable
from pathlib import Path
from typing import Literal

import numpy as np

from sorting.bubble import bubble_sort
from sorting.insertion import insertion_sort
from sorting.merge import merge_sort


def generate_input_data(
    seed: int,
    array_size: int,
    *,
    how: Literal["random", "sorted", "anti-sorted"] = "random",
) -> list:
    """Generate a `list` containing the integers `0:array_size` in some order.

    The output array contains the integers from `0` to `array_size-1` (inclusive).

    `how` dictates the ordering of the elements when the array is returned:
    - `"random"`: The order of the elements is random, determined by the `seed`
      and a call to `np.random.Generator.shuffle`.
    - `"sorted"`: Elements are returned sorted (`0` first and ascending to
      `array_size-1`).
    - `"anti-sorted"`: Elements are returned in reverse order (`array_size-1` first
      and descending to `0`).
    """
    data = list(range(array_size))
    if how == "random":
        rng = np.random.Generator(np.random.PCG64(seed=seed))
        rng.shuffle(data)
    if how == "anti-sorted":
        data.reverse()
    return data


def record_execution_time(
    method: Callable[[list], list], input_data: list, *, repeats: int
) -> float:
    """Record the execution time of a sorting method.

    Record the execution time of the sorting method `method` when called on the
    `input_data`. This will be done `repeats` times, with the minimum recorded
    execution time being returned by this function.

    Args:
        method: Callable[[list], list]
            One of `bubble_sort`, `insertion_sort`, or `merge_sort`. The sorting
            algorithm that will be executed on the `input_data`.
        input_data: list
            Input data to pass to the sorting method.
        repeats: int
            Number of repeats to run when recording execution time. Minimum
            execution time across all repeats is returned.

    Returns:
        float:
            Execution time of the sorting `method` on the `input_data`.
    """
    execution_times = timeit.repeat(
        "method(input_data)",
        repeat=repeats,
        globals={"method": method, "input_data": input_data},
    )
    return min(execution_times)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        prog="sorting-timing",
        description="Python script for timing the execution of sorting algorithms when the input array sizes are scaled. "
        "Saves the recorded execution times and the input sizes to a `.npz` file, so data can be later loaded and plotted.",
    )
    parser.add_argument(
        "seed",
        type=int,
        nargs="?",
        default=0,
        help="RNG seed to use when shuffling data arrays.",
    )
    parser.add_argument(
        "-r",
        "--repeats",
        type=int,
        default=1,
        help="Number of repeats for each call to a sorting algorithm. "
        "Minimum execution time across all repeats is reported.",
    )
    parser.add_argument(
        "-f",
        "--fast",
        action="store_true",
        help="Use a smaller range of input sizes. "
        "Helpful when running the script to see if the times are recorded correctly, as it reduces the runtime. "
        "Do not pass this option if you want to gather runtime data for the complete range of input sizes.",
    )
    parser.add_argument(
        "-s",
        "--save",
        type=Path,
        default=Path(__file__).parent / ".." / "outputs" / "out.npz",
        help="File to save generated scaling data to. Defaults to 'outputs/out.npz'.",
    )
    parser.add_argument(
        "-o",
        "--how",
        type=str,
        default="random",
        help="How the input data should be sorted. "
        "'random', 'sorted', or 'anti-sorted' are valid options.",
    )

    args = parser.parse_args()
    save_to = Path(args.save)
    save_to.parent.mkdir(exist_ok=True, parents=True)

    if args.how not in ["random", "sorted", "anti-sorted"]:
        raise ValueError(
            f"Argument value for HOW ({args.how}) "
            "not recognised, check --help for valid options."
        )
    if not args.fast:
        input_sizes = np.unique(
            np.logspace(0.0, 6.0, num=6 * 2 - 1, base=2.0, endpoint=True, dtype=int)
        )
    else:
        input_sizes = np.unique(
            np.logspace(0.0, 4.0, num=6 * 2 - 1, base=2.0, endpoint=True, dtype=int)
        )
    n_sizes = input_sizes.size

    execution_times = {
        "bubble": np.zeros_like(input_sizes, dtype=float),
        "insertion": np.zeros_like(input_sizes, dtype=float),
        "merge": np.zeros_like(input_sizes, dtype=float),
    }

    # Gather execution times whilst scaling input array sizes
    for i, array_size in enumerate(input_sizes):
        print(f"({i + 1} / {n_sizes}) Array size: {array_size}")
        input_data = generate_input_data(
            seed=args.seed, array_size=array_size, how=args.how
        )

        for method_name, method in [
            ("bubble", bubble_sort),
            ("insertion", insertion_sort),
            ("merge", merge_sort),
        ]:
            print(f"\t{method_name}", end=": ", flush=True)
            t_exe = record_execution_time(method, input_data, repeats=args.repeats)
            execution_times[method_name][i] = t_exe
            print(f"{t_exe:.2e}s", end="\n", flush=True)
        print("\n", end="", flush=True)

    np.savez(save_to, input_sizes=input_sizes, **execution_times)
