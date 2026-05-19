import numpy as np
from data import generate_input, generate_target
from lms import lms, compute_cumulative_mse, compute_steady_state_mse
from plot import plot_multiple_mse

def various_step_size():
  N = 500
  M = 2

  mu = [0.01, 0.1, 0.5, 1]
  errors = []
  labels = []

  x = generate_input()
  d = generate_target(x)

  for u in mu:
    y, e = lms(x, d, u, M)
    errors.append(compute_cumulative_mse(e))
    labels.append(f"mu = {u}")

  plot_multiple_mse(errors, labels, "Step Size Convergence Analysis")


def analyze_filter_length():
  """Analyze impact of filter length on convergence"""
  print("\n--- Filter Length Impact ---")
  N = 500
  mu = 0.1
  M_values = [2, 5, 10, 20]
  
  x = generate_input()
  d = generate_target(x)
  
  mse_curves = []
  labels = []
  
  for M in M_values:
    y, e = lms(x, d, mu, M)
    mse_cum = compute_cumulative_mse(e)
    mse_curves.append(mse_cum)
    labels.append(f"M = {M}")
    study_state_mse = compute_steady_state_mse(e)
    print(f"M = {M}: SS-MSE = {study_state_mse:.6f}")
  
  plot_multiple_mse(mse_curves, labels, "Filter Length Impact")


def analyze_step_size_detailed():
  """Detailed analysis of step size impact"""
  print("\n--- Step Size Analysis ---")
  N = 500
  M = 2
  mu_values = [0.001, 0.01, 0.1, 0.5]
  
  x = generate_input()
  d = generate_target(x)
  
  mse_curves = []
  labels = []
  
  for mu in mu_values:
    y, e = lms(x, d, mu, M)
    mse_cum = compute_cumulative_mse(e)
    mse_curves.append(mse_cum)
    labels.append(f"μ = {mu}")
    ss_mse = compute_steady_state_mse(e)
    print(f"μ = {mu}: SS-MSE = {ss_mse:.6f}")
  
  plot_multiple_mse(mse_curves, labels, "Step Size Impact")


def stability_different_signals():
  """Test LMS stability with different signal types"""
  print("\n--- Stability: Different Input Signals ---")
  N = 500
  M = 2
  mu = 0.1
  
  # Different signal types
  white_noise = np.random.randn(N)
  colored_noise = np.zeros(N)
  for n in range(1, N):
    colored_noise[n] = 0.9 * colored_noise[n-1] + np.random.randn()
  
  sinusoid = np.sin(2 * np.pi * 0.1 * np.arange(N))
  
  signals = [white_noise, colored_noise, sinusoid]
  signal_names = ["White Noise", "Colored Noise", "Sinusoid"]
  
  mse_curves = []
  labels = []
  
  for sig, name in zip(signals, signal_names):
    # Normalize
    sig = sig / np.std(sig)
    d = generate_target(sig)
    
    y, e = lms(sig, d, mu, M)
    mse_cum = compute_cumulative_mse(e)
    mse_curves.append(mse_cum)
    labels.append(name)
    ss_mse = compute_steady_state_mse(e)
    print(f"{name}: SS-MSE = {ss_mse:.6f}")
  
  plot_multiple_mse(mse_curves, labels, "Stability: Different Signal Types")