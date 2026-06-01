import json
import pandas as pd
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent


class FunnelEngine:

    def __init__(
        self,
        session_file=None,
        csv_file=None
    ):
        self.session_file = Path(session_file) if session_file is not None else ROOT_DIR / "outputs/events/session_events.json"
        self.csv_file = Path(csv_file) if csv_file is not None else ROOT_DIR / "data" / "pos" / "Brigade_Bangalore_10_April_26 (1)bc6219c.csv"

    def generate_funnel(self):

        with open(self.session_file, "r") as f:
            sessions = json.load(f)

        visitors = len(sessions)

        df = pd.read_csv(self.csv_file)

        transactions = (
            df["invoice_number"]
            .dropna()
            .nunique()
        )

        conversion_rate = (
            round(
                (transactions / visitors) * 100,
                2
            )
            if visitors > 0
            else 0
        )

        return {
            "visitors": visitors,
            "transactions": int(transactions),
            "conversionRate": conversion_rate
        }


if __name__ == "__main__":

    engine = FunnelEngine()

    print(
        engine.generate_funnel()
    )