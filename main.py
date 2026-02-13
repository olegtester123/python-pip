"""Simple demo using the requests dependency."""
import requests

def main():
    # Quick sanity check: requests is importable and has a version
    print(f"requests version: {requests.__version__}")
    print("Dependency is reachable and working.")

if __name__ == "__main__":
    main()
