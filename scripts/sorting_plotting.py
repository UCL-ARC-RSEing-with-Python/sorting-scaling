import argparse
from pathlib import Path
from typing import Literal

import matplotlib.pyplot as plt
import numpy as np


def plot_scaling_results(
    execution_times: dict[Literal["bubble", "insertion", "merge"], np.ndarray],
    input_sizes: np.ndarray,
) -> plt.Figure:
    """Plot sorting algorithm execution time scaling with array input size.

    Args:
        execution_times: dict[str, np.ndarray]
            Execution times for each of the sorting algorithms. Keys are
            'bubble', 'insertion', and 'merge' corresponding to the
            respective sorting methods.
        input_sizes: np.ndarray
            The number of elements in the array to sort. `input_sizes[i]`
            is the size of the input array that resulted in an execution
            time of `execution_times[method][i]`.

    Returns:
        plt.Figure:
            Figure object containing the plot.
    """
    fig = plt.figure()

    # Create your plot(s) in a manner that you see fit.
    # One axes for all 3 algorithms? Separate axes that share the x-values?
    # Up to you, just make sure it's readable!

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
        default=Path(__file__).parent / "outputs" / "plot.png",
        help="File to save generated plot of scaling data to. Defaults to 'outputs/plot.png'.",
    )
    args = parser.parse_args()
    save_to = Path(args.save)
    save_to.parent.mkdir(exist_ok=True, parents=True)

    data = np.load(args.npz_fle)

    plot = plot_scaling_results(data["execution_times"], data["input_sizes"])
    plot.savefig(save_to)
    plot.show()
