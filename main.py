from test import various_step_size, analyze_filter_length, analyze_step_size_detailed, stability_different_signals


def main():
    print("=== LMS Analysis ===\n")
    
    print("1. Step Size Convergence")
    various_step_size()
    
    print("\n2. Filter Length Impact")
    analyze_filter_length()
    
    print("\n3. Step Size Impact (Detailed)")
    analyze_step_size_detailed()
    
    print("\n4. Stability: Different Signals")
    stability_different_signals()
    
    print("\n=== Completed ===")


if __name__ == "__main__":
    main()
