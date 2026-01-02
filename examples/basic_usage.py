
from pathlib import Path
import sys
# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.core import PolicyEngine

def main():
    engine = PolicyEngine()
    print(f"Policy Engine Initialized with {len(engine.policies)} policies.")

if __name__ == "__main__":
    main()