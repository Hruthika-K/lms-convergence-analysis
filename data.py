import numpy as np

def generate_input():
  #generates array x of length N 
  N = 500
  x = np.random.randn(N)
  return x

def generate_target(x):
    N = len(x)
    d = np.zeros(N)

    for n in range(1, N):
        d[n] = 0.5*x[n] - 0.3*x[n-1]

    return d
