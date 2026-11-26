import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def plot_scaling_results(
    bubble: np.ndarray,
    insertion: np.ndarray,
    merge: np.ndarray,
    input_sizes: np.ndarray,
) -> plt.Figure:
    """Plot sorting algorithm execution time scaling with array input size.

    Args:
        bubble: np.ndarray
            Execution time for the `bubble_sort` algorithm.
        insertion: np.ndarray
            Execution time for the `insertion_sort` algorithm.
        merge: np.ndarray
            Execution time for the `merge_sort` algorithm.
        input_sizes: np.ndarray
            The number of elements in the array to sort. `input_sizes[i]`
            is the size of the input array that resulted in an execution
            time of `execution_times[method][i]`.

    Returns:
        plt.Figure:
            Figure object containing the plot.
    """
    fig, ax = plt.subplots(1, 1)
    ax: plt.Axes

    ax.loglog(input_sizes, bubble, "blue", base=2.0, label="Bubble")
    ax.loglog(input_sizes, insertion, "red", base=2.0, label="Insertion")
    ax.loglog(input_sizes, merge, "green", base=2.0, label="Merge")

    ax.set_xlabel(r"List size, $N$")
    ax.set_ylabel("Execution time, s")
    ax.grid(visible=True, which="both")

    ax.legend()

    if save_to:
        fig.savefig(save_to)
    return fig


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        prog="sorting-plotting",
        description="Creates plots of the execution time data recorded by `sorting-timing`.",
    )
    parser.add_argument(
        "npz_file",
        type=Path,
        nargs=1,
        help="Path to the .npz file containing execution time results."
        "This file must contain 4 arrays...FIXME",
    )
    parser.add_argument(
        "-s",
        "--save",
        type=Path,
        default=Path(__file__).parent / ".." / "outputs" / "plot.png",
        help="File to save generated plot of scaling data to. Defaults to 'outputs/plot.png'.",
    )
    args = parser.parse_args()
    save_to = Path(args.save)
    save_to.parent.mkdir(exist_ok=True, parents=True)

    data = np.load(args.npz_file[0])

    plot = plot_scaling_results(**data)
    plot.savefig(save_to)
    plot.show()
