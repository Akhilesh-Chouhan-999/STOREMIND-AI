import pandas as pd
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent


class ConversionEngine:

    def __init__(
        self,
        csv_file=None
    ):
        if csv_file is None:
            self.csv_file = ROOT_DIR / "data" / "pos" / "Brigade_Bangalore_10_April_26 (1)bc6219c.csv"
        else:
            self.csv_file = Path(csv_file)

    def get_conversion_metrics(self):

        df = pd.read_csv(
            self.csv_file
        )

        invoices = int(
            df["invoice_number"]
            .dropna()
            .nunique()
        )

        revenue = float(
            df["GMV"].sum()
        )

        avg_basket = (
            revenue / invoices
            if invoices > 0
            else 0
        )

        return {

            "transactions":
            invoices,

            "totalRevenue":
            round(
                revenue,
                2
            ),

            "avgBasketValue":
            round(
                avg_basket,
                2
            )
        }


if __name__ == "__main__":

    engine = (
        ConversionEngine()
    )

    print(
        engine.get_conversion_metrics()
    )