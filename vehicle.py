class Vehicle:
    """Représente un véhicule et sa consommation."""
    
    def __init__(self, model, fuel_consumption):
        self.model = model
        self.fuel_consumption = fuel_consumption  # L/km

    def fuel_needed(self, distance):
        """Calcule la quantité de carburant nécessaire."""
        return distance * self.fuel_consumption