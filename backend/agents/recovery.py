class ResourceRecoveryAgent:
    def __init__(self):
        # Basic rule-based mapping
        self.mapping = {
            "Wet": "Composting Unit A",
            "Dry": "Landfill B",
            "Recyclable": "Recycling Center C",
            "Hazardous": "Special Treatment Facility D"
        }

    def determine_facility(self, waste_type: str) -> str:
        """
        Determines the appropriate facility for a given waste type.
        """
        return self.mapping.get(waste_type, "Unknown Facility")
