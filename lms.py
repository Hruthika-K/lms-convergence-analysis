import numpy as np

def lms(x, d, u, M):
  N = len(x)
  w = np.zeros(M)
  y = np.zeros(N)
  e = np.zeros(N)

  for n in range(M, N):

    x_val = x[n:n-M:-1]

    y[n]= np.dot(w, x_val)

    #error calculation
    e[n] = d[n] - y[n]

    #weight updation
    w = w + u * x_val * e[n]
  
  return y, e


def compute_cumulative_mse(error_signal):
  """Compute running-average MSE up to each iteration.

  Returns an array `cum_mse` where `cum_mse[n] = (1/(n+1)) * sum_{k=0..n} e[k]^2`.
  """
  squared = error_signal**2
  return np.cumsum(squared) / np.arange(1, len(squared) + 1)


def compute_steady_state_mse(error_signal, percentage=0.2):
  """Compute average MSE over the final `percentage` portion.

  Default uses last 20% of samples to estimate steady-state error.
  """
  if percentage <= 0 or percentage > 1:
    raise ValueError("percentage must be in (0, 1]")
  start = int(len(error_signal) * (1 - percentage))
  return np.mean(error_signal[start:]**2)
