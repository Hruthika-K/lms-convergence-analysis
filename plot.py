import matplotlib.pyplot as plt
import numpy as np

def plot_error(e, title):

  plt.figure(figsize=(8,5))
  plt.plot(e**2)
  plt.title(title)
  plt.xlabel("Iterations")
  plt.ylabel("Error^2")
  plt.grid(True)
  plt.show()


def plot_multiple(errors, labels, title):

  plt.figure(figsize=(10,6))
  
  for i in range(len(errors)):
    plt.plot(errors[i]**2, label = labels[i], linewidth=2)

  plt.title(title, fontsize=14, fontweight='bold')
  plt.xlabel("Iterations", fontsize=12)
  plt.ylabel("Error^2", fontsize=12)

  plt.legend(fontsize=11, loc='best')
  plt.grid(True)
  plt.tight_layout()
  plt.show()


def plot_mse(mse_values, title, ylabel="MSE (dB)"):
  """Plot MSE over iterations (linear scale)"""
  plt.figure(figsize=(10,6))
  arr = np.asarray(mse_values, dtype=float)
  arr = np.nan_to_num(arr, nan=0.0, posinf=1e12, neginf=0.0)
  plt.plot(arr, linewidth=2, color='blue')
  plt.title(title, fontsize=14, fontweight='bold')
  plt.xlabel("Iterations", fontsize=12)
  plt.ylabel(ylabel.replace('(dB)','').strip(), fontsize=12)
  plt.grid(True, alpha=0.3)
  plt.tight_layout()
  plt.show()


def plot_multiple_mse(mse_list, labels, title):
  """Plot multiple MSE curves (linear scale) for comparison"""
  plt.figure(figsize=(10,6))
  
  for i, mse in enumerate(mse_list):
    arr = np.asarray(mse, dtype=float)
    # assume arr is already MSE (nonnegative). If not, take squared magnitude
    if np.any(arr < 0):
      arr = (arr**2)
    arr = np.nan_to_num(arr, nan=0.0, posinf=1e12, neginf=0.0)
    plt.plot(arr, label=labels[i], linewidth=2.5)
  
  plt.title(title, fontsize=14, fontweight='bold')
  plt.xlabel("Iterations", fontsize=12)
  plt.ylabel("MSE", fontsize=12)
  plt.legend(fontsize=11, loc='best')
  plt.grid(True, alpha=0.3)
  plt.tight_layout()
  plt.show()


def plot_mse_heatmap(mse_matrix, mu_values, M_values, title):
  """Plot heatmap of MSE for different mu and M values"""
  plt.figure(figsize=(10,8))
  im = plt.imshow(mse_matrix, aspect='auto', cmap='viridis', origin='lower')
  plt.colorbar(im, label='Steady-State MSE')
  plt.xlabel('Filter Length (M)', fontsize=12)
  plt.ylabel('Step Size (μ)', fontsize=12)
  plt.title(title, fontsize=14, fontweight='bold')
  plt.xticks(range(len(M_values)), M_values)
  plt.yticks(range(len(mu_values)), [f'{m:.3f}' for m in mu_values])
  plt.tight_layout()
  plt.show()
