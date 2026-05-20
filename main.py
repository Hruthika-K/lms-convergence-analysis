from test import various_step_size, analyze_filter_length, analyze_step_size_detailed, stability_different_signals
from plot import plot_gallery


def main():
    print("=== LMS Analysis ===\n")

    # Run analyses but collect results instead of plotting individually
    print("1. Step Size Convergence")
    errors1, labels1, title1 = various_step_size()
    errors2, labels2, title2 = analyze_filter_length()
    errors3, labels3, title3 = analyze_step_size_detailed()
    errors4, labels4, title4 = stability_different_signals()

    # Display all four analyses together in a 2x2 gallery
    mse_groups = [errors1, errors2, errors3, errors4]
    label_groups = [labels1, labels2, labels3, labels4]
    titles = [title1, title2, title3, title4]

    plot_gallery(mse_groups, label_groups, titles, ncols=2)

    print("=== Completed ===")


if __name__ == "__main__":
    main()
