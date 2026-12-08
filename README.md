# Sorting Scaling

This repository contains a small Python package that provides an implementation of three sorting algorithms:

- Bubble sort, <https://en.wikipedia.org/wiki/Bubble_sort>.
- Insertion sort, <https://en.wikipedia.org/wiki/Insertion_sort>.
- Merge sort, <https://en.wikipedia.org/wiki/Merge_sort>.

Each of these algorithms can be used to sort a `list` of numbers (or more generally, a container with elements that support comparison) into order.
All the algorithms take the `list` to sort as their input, and return a new list that contains the sorted values.

Whilst all the algorithms will all return the same answer, they do not operate in the same way and thus we will observe differences between the performance of each algorithm as we vary the inputs that we want to sort.

## Outline of Repository Code

- The package code can be found inside the `src` directory.
  The three sorting algorithms can be imported from the respectively-named files.
- The `scripts` directory contains the two scripts, which we will use to measure the performance of the various sorting algorithms.
  You will be completing these scripts as part of the exercises.

> [!NOTE]
> The `sorting_timing.py` script generates an array of list sizes for the algorithms to sort via `np.logspace`.
> The range that is provided typically results in the script taking around 5-10mins to complete, using 1 repeat for each input size.
> As such, when you are first starting to fill in the blanks in the script and just want to check if things are working, we recommend reducing the range of input sizes - `sorting_timing.py` accepts a `--fast` flag to do this.
> When you're happy that your code is working, you can drop the `--fast` flag to have the script run over the full range of input sizes.

- The `tests` directory contains a few basic tests for the sorting algorithms to check that they are actually doing the right thing, _and_ to help flag if you accidentally change something about the methods themselves.
  You can run the tests using `pytest`.

## Running the Scripts

You will first need to install the `sorting` package provided by the repository - we recommend you do this in editable mode, like we did in week 7, when we were developing Python packages. In the Python environment that you want to install the package into (we recommend your `comp0233` environment if you aren't sure), install the package in editable mode:

```bash
# Activate the environment that you want to install the package into.
# If you're not using conda for your environment management, swap this command out for
# the one that your environment manager uses.
(base) $ conda activate comp0233
# Install the package in editable mode
(comp0233) $ pip install -e .
```

Once the package is installed, you should be able to run both scripts from the repository root:

```bash
# The --help flags will give you the command-line options.
# You can swap --help out for the actual options you want to use.
(comp0233) $ python scripts/sorting_timing.py --help
(comp0233) $ python scripts/sorting_plotting.py --help
```

(There is no need to re-install the package every time you want to run the scripts).
