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


def plot_gallery(mse_groups, label_groups, titles, ncols=2, figsize=(12, 8)):
  """Plot multiple analysis results together in a grid of subplots.

  - `mse_groups`: list of lists/arrays (each element is a list of MSE curves for one analysis)
  - `label_groups`: list of label-lists matching `mse_groups`
  - `titles`: list of subplot titles
  """
  nplots = len(mse_groups)
  ncols = max(1, ncols)
  nrows = (nplots + ncols - 1) // ncols

  fig, axes = plt.subplots(nrows=nrows, ncols=ncols, figsize=figsize)
  if nrows * ncols == 1:
    axes = [axes]
  else:
    axes = axes.flatten()

  for i in range(len(axes)):
    ax = axes[i]
    if i < nplots:
      mse_list = mse_groups[i]
      labels = label_groups[i]
      for j, mse in enumerate(mse_list):
        arr = np.asarray(mse, dtype=float)
        arr = np.nan_to_num(arr, nan=0.0, posinf=1e12, neginf=0.0)
        ax.plot(arr, label=labels[j], linewidth=1.8)
      ax.set_title(titles[i], fontsize=12, fontweight='bold')
      ax.set_xlabel('Iterations')
      ax.set_ylabel('MSE')
      ax.grid(True, alpha=0.3)
      ax.legend(fontsize=9)
    else:
      ax.axis('off')

  plt.tight_layout()
  plt.show()
