import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

sys.path.append(
    str(ROOT_DIR)
)

from analytics.zone_assignment_engine import (
    ZoneAssignmentEngine
)


class ZoneAnalytics:

    def __init__(self):

        self.engine = (
            ZoneAssignmentEngine()
        )

    def get_zone_data(self):

        return (
            self.engine
            .assign_zones()
        )


if __name__ == "__main__":

    analytics = (
        ZoneAnalytics()
    )

    print(
        analytics.get_zone_data()
    )