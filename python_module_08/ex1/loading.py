import sys
import importlib


def check_dependency(package_name):
    """Check if a package is installed and return its version."""
    try:
        module = importlib.import_module(package_name)
        version = getattr(module, "__version__", "unknown")
        return True, version
    except ImportError:
        return False, None


def check_all_dependencies():
    """Check all required dependencies and return status dict."""
    print("LOADING STATUS: Loading programs...")
    print("Checking dependencies:")

    required_packages = {
        "pandas": "Data manipulation",
        "numpy": "Data generation",
        "matplotlib": "Visualization",
    }

    statuses = {}
    all_ok = True

    for package, description in required_packages.items():
        available, version = check_dependency(package)
        statuses[package] = available
        if available:
            print(f"  [OK] {package} ({version}) - {description} ready")
        else:
            print(f"  [MISSING] {package} - {description} NOT available")
            all_ok = False

    return statuses, all_ok


def show_installation_instructions():
    """Show instructions for installing missing dependencies."""
    print()
    print("Some dependencies are missing. To install them:")
    print()
    print("  Using pip:")
    print("    pip install -r requirements.txt")
    print()
    print("  Using Poetry:")
    print("    poetry install")
    print("    poetry run python loading.py")


def analyze_matrix_data():
    """Analyze simulated Matrix data using pandas, requests, matplotlib."""
    import pandas as pd
    import numpy as np
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt

    print()
    print("Analyzing Matrix data...")

    sectors = [f"Sector-{i % 10}" for i in range(1000)]

    data = {
        "sector": sectors,
        "house_price": np.random.randint(180000, 450000, size=1000),
        "houses_in_sale": np.random.randint(20, 150, size=1000),
        "days_in_market": np.random.randint(30, 120, size=1000),
    }

    df = pd.DataFrame(data)

    print(f"Processing {len(df)} data points...")

    summary = df[["house_price",
                  "houses_in_sale", "days_in_market"]].describe()

    print()
    print("Matrix Data Summary:")
    print(summary.to_string())

    sector_avg_price = (
        df.groupby("sector")["house_price"]
        .mean()
        .sort_values(ascending=False)
    )

    print()
    print("Top 3 sectors by house prices:")
    for sector, price in sector_avg_price.head(3).items():
        print(f"  {sector}: €{price:,.0f}")

    print()
    print("Generating visualization...")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle("Matrix Housing Analysis", fontsize=14, color="green")
    fig.patch.set_facecolor("black")

    for ax in axes:
        ax.set_facecolor("#0a0a0a")
        ax.tick_params(colors="green")
        for spine in ax.spines.values():
            spine.set_color("green")

    axes[0].hist(df["house_price"], bins=30, color="#00ff41",
                 edgecolor="black", alpha=0.85)
    axes[0].set_title("House Price Distribution", color="green")
    axes[0].set_xlabel("Price (€)", color="green")
    axes[0].set_ylabel("Frequency", color="green")

    sector_avg_price.plot(kind="bar", ax=axes[1],
                          color="#00ff41", edgecolor="black")
    axes[1].set_title("Average House Price by Sector", color="green")
    axes[1].set_xlabel("Sector", color="green")
    axes[1].set_ylabel("Average Price (€)", color="green")
    axes[1].tick_params(axis="x", rotation=45, colors="green")

    plt.tight_layout()

    output_path = "matrix_analysis.png"
    plt.savefig(output_path)
    plt.close()
    print("Analysis complete!")
    print(f"Results saved to: {output_path}")


def main():
    statuses, all_ok = check_all_dependencies()

    if not all_ok:
        show_installation_instructions()
        sys.exit(1)

    analyze_matrix_data()


if __name__ == "__main__":
    main()
