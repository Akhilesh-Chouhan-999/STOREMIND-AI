import pandas as pd
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent


class BrandAnalytics:

    def __init__(
        self,
        csv_file=None
    ):
        if csv_file is None:
            self.csv_file = ROOT_DIR / "data" / "pos" / "Brigade_Bangalore_10_April_26 (1)bc6219c.csv"
        else:
            self.csv_file = Path(csv_file)

    def get_top_brands(self):

        df = pd.read_csv(
            self.csv_file
        )

        result = (
            df.groupby(
                "brand_name"
            )["GMV"]
            .sum()
            .sort_values(
                ascending=False
            )
            .head(10)
        )

        return result.to_dict()


if __name__ == "__main__":

    engine = BrandAnalytics()

    brands = (
        engine.get_top_brands()
    )

    print(brands)