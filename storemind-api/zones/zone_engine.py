from zones.zone_config import ZONES


class ZoneEngine:

    def __init__(self):

        self.zones = ZONES

    def get_zone(
        self,
        x,
        y
    ):

        for (
            zone_name,
            coords
        ) in self.zones.items():

            x1, y1, x2, y2 = coords

            if (
                x1 <= x <= x2
                and
                y1 <= y <= y2
            ):
                return zone_name

        return None