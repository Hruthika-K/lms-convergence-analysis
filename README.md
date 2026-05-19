# LMS (Least Mean Squares) Analysis

This simple repository implements a basic LMS adaptive filter and small experiments for convergence, filter-length impact, step-size impact, and stability under different input signals.

**Contents**

- `lms.py` — LMS implementation and two MSE helper functions: `compute_cumulative_mse` and `compute_steady_state_mse`.
- `data.py` — Signal and target generation helpers.
- `test.py` — Small experiment scripts (step-size, filter-length, stability).
- `plot.py` — Plotting helpers for MSE/error curves.
- `main.py` — Runner that calls the simple experiments.

## Overview

LMS is an adaptive algorithm that estimates a filter `w` of length `M` to model a desired signal `d[n]` from input `x[n]` by iteratively updating the weights with the rule:

$$
w_{n+1} = w_n + \mu \; x_n \; e_n
$$

where $e_n = d_n - y_n$, $y_n = w_n^T x_n$, and $\mu$ is the step size.

## Flowchart

```mermaid
flowchart TD
  A[Start: generate input x(n)] --> B[Generate target d(n) from x(n)]
  B --> C[Initialize weights w (length M)]
  C --> D[For n = M..N-1]
  D --> E[Form input vector x_n (last M samples)]
  E --> F[Compute output y_n = w^T x_n]
  F --> G[Compute error e_n = d_n - y_n]
  G --> H[Update weights w = w + mu * x_n * e_n]
  H --> D
  D --> I[After loop: compute MSE metrics & plot]
  I --> Z[End]
```

Rough figure (ASCII)

```
[Generate x(n)] -> [Generate d(n) from x(n)] -> [Init w (M taps)]
      -> [Loop n=M..N-1] -> [Form x_n] -> [y_n = w^T x_n] -> [e_n = d_n - y_n]
      -> [w = w + mu * x_n * e_n] -> [After loop: compute MSE & plot]
```

## MSE functions

- `compute_cumulative_mse(error_signal)` — returns the running-average MSE per iteration (useful to plot convergence).  Example: `cum = compute_cumulative_mse(e)`.
- `compute_steady_state_mse(error_signal, percentage=0.2)` — returns the average squared error over the final `percentage` portion (default last 20%). Use to compare steady-state performance across configurations.

## Quick usage

Run the example runner:

```bash
python main.py
```

This will execute the simple experiments in `test.py` and show MSE/error plots using `matplotlib`.

## Reproducible experiments

To get stable plots, average MSE curves over multiple independent realizations (repeat input generation and average `compute_cumulative_mse(e)` across runs). You can add a loop in `test.py` that runs experiments `R` times and computes a mean curve.

## Files to inspect

- See `lms.py` for the core algorithm and comments about `M` (filter length).  The main weight vector is created with `w = np.zeros(M)`.
- See `test.py` for examples of how experiments call the functions and produce plots.

## Requirements

- `numpy`
- `matplotlib`

Install with:

```bash
pip install numpy matplotlib
```

## Next steps (suggested)

- Add a small `requirements.txt`.
- Add a simple unit test file `tests/test_mse.py` showing the MSE helpers on a fixed error vector.
- Add averaging over multiple realizations for smoother curves.

---

If you want, I can also: add example outputs (save generated plots to `figures/`), create `requirements.txt`, or add a short unit test. Which should I do next?
