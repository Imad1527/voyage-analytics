
import pandas as pd
from pathlib import Path

# Locate project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset location
FLIGHTS_FILE = BASE_DIR / "data" / "raw" / "flights.csv"


def load_flights():

    if not FLIGHTS_FILE.exists():
        raise FileNotFoundError(
            f"Flights dataset not found: {FLIGHTS_FILE}"
        )

    df = pd.read_csv(FLIGHTS_FILE)

    return df
