import sys
import os
import site


def detect_virtual_environment():
    """Detect if running inside a virtual environment."""
    in_venv = (
        hasattr(sys, 'real_prefix') or
        (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix)
    )
    return in_venv


def get_venv_name():
    """Extract the virtual environment name from VIRTUAL_ENV or prefix."""
    virtual_env = os.environ.get('VIRTUAL_ENV')
    if virtual_env:
        return os.path.basename(virtual_env), virtual_env
    if hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix:
        return os.path.basename(sys.prefix), sys.prefix
    return None, None


def get_package_location():
    """Return the site-packages path for the current environment."""
    try:
        packages = site.getsitepackages()
        return packages[0] if packages else site.getusersitepackages()
    except AttributeError:
        return site.getusersitepackages()


def show_outside_matrix():
    """Output when running outside a virtual environment."""
    print("MATRIX STATUS: You're still plugged in")
    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected")
    print()
    print("WARNING: You're in the global environment!")
    print("The machines can see everything you install.")
    print()
    print("To enter the construct, run:")
    print("  python -m venv matrix_env")
    print("  source matrix_env/bin/activate  # On Unix")
    print("  matrix_env\\Scripts\\activate      # On Windows")
    print()
    print("Then run this program again.")


def show_inside_matrix():
    """Output when running inside a virtual environment."""
    venv_name, venv_path = get_venv_name()
    package_path = get_package_location()

    print("MATRIX STATUS: Welcome to the construct")
    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {venv_name}")
    print(f"Environment Path: {venv_path}")
    print()
    print("SUCCESS: You're in an isolated environment!")
    print("Safe to install packages without affecting")
    print("the global system.")
    print()
    print("Package installation path:")
    print(f"  {package_path}")


def main():
    in_venv = detect_virtual_environment()

    if in_venv:
        show_inside_matrix()
    else:
        show_outside_matrix()


if __name__ == "__main__":
    main()
