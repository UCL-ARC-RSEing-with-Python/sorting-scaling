# Analysing Code Scaling with Input Size

In this exercise you will practice recording scaling information about code execution time with the size of the inputs to said code.

- Fork [the `sorting-scaling` repository](https://github.com/${org}/sorting-scaling), and then clone yourself a local copy.
  If you're working in a group, only one person will need to fork and clone today.
- Study the repository code and the `README.md` file.
  Make sure you understand:
  - What the code in the package provided by the repository does.
  - What the `scripts/sorting_timing.py` and `scripts/sorting_plotting.py` are meant to do.

Our objective is to determine the scaling relationship between the execution time ($t_{exe}$) of the three sorting algorithms provided by the package; `bubble_sort`, `insertion_sort`, and `merge_sort`, and the size of the input array ($N$) that they are asked to sort. We will do this by asking the algorithms to sort lists of increasing input size (number of elements) and timing how long each algorithm takes to do this. You will need to complete the missing steps in  the two scripts to achieve this.

## Write the Functionality for Recording Execution Times

We'll focus first on actually gathering data (numerical values) for $t_{exe}$ and $N$, for each of the three sorting methods.
As such, let's first focus on the `scripts/sorting_timing.py` file.

1. Complete the implementation of the `generate_input_data` function.
   Read the function's docstring to understand what it should be doing, and what it must return.
2. Next, implement the `record_execution_time` method.
   Remember that you should use a performance timer like `timeit.timeit` or `timeit.repeats` during your tests, and not a system-time recorder.

Once you have completed these steps, you should be able to run the script and see $t_{exe}$ being reported in your terminal. The script will also save the output data to an `.npz` file, which we will load into our plotting script. It is important to save the data after we generate it, since it takes a non-insignificant amount of time for the completed `sorting_timing.py` script to run! Once we have the data saved, we can then play around with formatting our plot without needing to constantly re-generate it, since we can just re-load it.

> [!TIP]
> You can pass the `--fast` flag to the script to have it run over a smaller range of input values.
> This will take less time to run, and is helpful if you just want to check that your implementations of `generate_input_data` and `record_execution_time` are working as intended.
> You can also run the script in debug mode with this flag if you want to place breakpoints to examine the input arrays you're generating.
> If you create the following `.vscode/launch.json` file in your repository;
>
> ```json
> {
>   "version": "0.2.0",
>   "configurations": [
>     {
>       "name": "Python Debugger: Current File with Arguments",
>       "type": "debugpy",
>       "request": "launch",
>       "program": "${file}",
>       "console": "integratedTerminal",
>       "args": "${command:pickArgs}"
>     }
>   ]
> }
> ```
>
> you will be able to use the "Python Debugger: Current File with Arguments" to run either of the scripts in debug mode, and will be prompted to enter the command-line arguments.

Use `sorting_timing.py` to gather $t_{exe}$ values for the full range of $N$ values. This will likely take between 5-10 mins to run, so be patient! React with your favourite emoji to this issue once you're able to see the execution times being reported, and saved to an `.npz` file. 🎉

## Interpret the Outputs

Now let's focus on creating a plot and determining the scaling relationships for each of the sorting algorithms. We'll use the `scripts/sorting_plotting.py` for this.

1. Implement the `plot_scaling_results` figure inside the `sorting_plotting.py` script.
   This function will receive the $t_{exe}$ values for each of the algorithms, and the input sizes $N$ that were used to collect them.
   It is up to you to produce a well-formatted plot using this information, plotting $t_{exe}$ (on the y-axis) against $N$ (on the x-axis).
2. Using the information from your plot, theorise about what the relationship between the execution time $t_{exe}$ and $N$ is for each of the algorithms.
   Is it a power-law (polynomial) relationship?
   Is it exponential?
   Can you format your plot in such a way as to help you back up your theory?
3. Based on your results, which of the sorting algorithms do you expect to be the best (in terms of minimising code run-time) for very large input sizes?
   What about for smaller input sizes?

> [!TIP]
> If you are struggling to figure out what the scaling on `merge_sort` is, consider plotting $\frac{t_{exe}}{\log N}$ against $N$ instead of just $t_{exe}$ against $N$.

Leave a comment on this issue containing your plot and your predictions about the scaling of the three sorting algorithms.
You might also want to explain how you came to the conclusions that you did.

## (Stretch) Control Variables

The `generate_input_data` function that we're using to create the arrays that need to be sorted currently shuffles the values `0:N` into a random order, and then this list is passed to each algorithm to sort.

1. Think about what this means for each of the algorithms.
   Could the original ordering of the input values have an impact on $t_{exe}$ for one (or more) of the sorting algorithms?
   Why / why not?
2. Write another function (or modify the existing function) so that instead of returning the values `0:N` in a random order, they are returned already sorted.
   Then, re-run your experiment from before and examine the scaling relationships.
   Has anything changed?
   Does this fit your expectations from part (1)?
3. Write another function (or modify the existing functions) so that instead of returning the values `0:N` in a random order, they are returned in *reverse* order (that is, from `N-1` through to `0`).
   Again, re-run your experiment from before using this form for the input data.
   What do you notice?
