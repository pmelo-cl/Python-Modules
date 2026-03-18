# ft_garden_analytics.py

class Plant:
    """Clase base para todo tipo de plantas."""
    def __init__(self, name, height):
        self.name = name
        self.height = height

    def grow(self, amount):
        """Incrementa la altura de la planta."""
        self.height += amount

    def __str__(self):
        return f"{self.name}: {self.height}cm"


class FloweringPlant(Plant):
    """Planta que produce flores."""
    def __init__(self, name, height, flower_color):
        super().__init__(name, height)
        self.flower_color = flower_color
        self.blooming = False

    def bloom(self):
        """Activa el estado de floración."""
        self.blooming = True

    def __str__(self):
        base = f"{self.name}: {self.height}cm, {self.flower_color} flowers"
        if self.blooming:
            base += " (blooming)"
        return base


class PrizeFlower(FloweringPlant):
    """Planta con flores que además tiene puntos de premio."""
    def __init__(self, name, height, flower_color, prize_points):
        super().__init__(name, height, flower_color)
        self.prize_points = prize_points

    def __str__(self):
        return super().__str__() + f", Prize points: {self.prize_points}"


class Garden:
    """Representa un huerto con un nombre y una colección de plantas."""
    def __init__(self, name):
        self.name = name
        self.plants = []
        self.total_growth = 0   # acumulado de cm de crecimiento

    def add_plant(self, plant):
        """Añade una planta al huerto e imprime un mensaje."""
        self.plants.append(plant)
        print(f"Added {plant.name} to {self.name}'s garden")

    def help_grow(self, amount=1):
        """Ayuda a todas las plantas a crecer la cantidad indicada."""
        print(f"{self.name} is helping all plants grow...")
        for plant in self.plants:
            plant.grow(amount)
            self.total_growth += amount
            print(f"{plant.name} grew {amount}cm")

    def report(self, manager):
        """
        Genera un informe completo del huerto utilizando las estadísticas
        proporcionadas por GardenManager.GardenStats.
        """
        print(f"=== {self.name}'s Garden Report ===")
        print("Plants in garden:")
        for plant in self.plants:
            print(f"- {plant}")

        # Estadísticas mediante la clase anidada
        num_plants = GardenManager.GardenStats.count_plants(self)
        total_growth = self.total_growth
        type_counts = GardenManager.GardenStats.type_counts(self)
        print(f"Plants added: {num_plants}, Total growth: {total_growth}cm")
        print(f"Plant types: {type_counts['regular']} regular, "
              f"{type_counts['flowering']} flowering, "
              f"{type_counts['prize']} prize flowers")

        # Validación de alturas
        valid = GardenManager.GardenStats.height_validation(self)
        print(f"Height validation test: {valid}")

        # Puntuaciones de todos los huertos gestionados
        scores = {}
        for garden in manager.gardens:
            scores[garden.name] = GardenManager.GardenStats.score(garden)
        score_str = ", ".join(f"{name}: {score}" for name, score in
                              scores.items())
        print(f"Garden scores - {score_str}")
        print(f"Total gardens managed: {len(manager.gardens)}")


class GardenManager:
    """Gestiona múltiples huertos y proporciona herramientas de análisis."""

    def __init__(self):
        self.gardens = []

    def add_garden(self, garden):
        """Añade un huerto a la gestión."""
        self.gardens.append(garden)

    def get_garden(self, name):
        """Devuelve el huerto con el nombre indicado, o None si no existe."""
        for garden in self.gardens:
            if garden.name == name:
                return garden
        return None

    def create_garden_network(self):
        """
        Construye una red (diccionario) con información resumida de todos \
        los huertos.
        """
        network = {}
        for garden in self.gardens:
            network[garden.name] = {
                'plants': [plant.name for plant in garden.plants],
                'total_growth': garden.total_growth,
                'score': self.GardenStats.score(garden)
            }
        return network

    # ------------------------------------------------------------
    # Clase anidada para estadísticas
    # ------------------------------------------------------------
    class GardenStats:
        """
        Colección de métodos estáticos para calcular estadísticas \
        de un huerto.
        """

        @staticmethod
        def count_plants(garden):
            return len(garden.plants)

        @staticmethod
        def total_growth(garden):
            return garden.total_growth

        @staticmethod
        def type_counts(garden):
            counts = {'regular': 0, 'flowering': 0, 'prize': 0}
            for plant in garden.plants:
                if isinstance(plant, PrizeFlower):
                    counts['prize'] += 1
                elif isinstance(plant, FloweringPlant):
                    counts['flowering'] += 1
                else:
                    counts['regular'] += 1
            return counts

        @staticmethod
        def height_validation(garden):
            """Comprueba que todas las alturas sean positivas."""
            return all(plant.height > 0 for plant in garden.plants)

        @staticmethod
        def score(garden):
            """
            Calcula la puntuación de un huerto:
            suma de alturas + 4 * total de puntos de premio.
            """
            total_height = sum(plant.height for plant in garden.plants)
            total_prize = sum(
                plant.prize_points for plant in garden.plants
                if isinstance(plant, PrizeFlower)
            )
            return total_height + 4 * total_prize

    # ------------------------------------------------------------
    # Método de clase y función utilitaria (fuera del contexto de un huerto)
    # ------------------------------------------------------------
    @classmethod
    def create_with_default_gardens(cls):
        """
        Método de clase que crea un GardenManager con dos huertos predefinidos:
        Alice (con las plantas del ejemplo) y Bob (con un árbol simple).
        """
        manager = cls()

        # Huerto de Alice
        alice = Garden("Alice")
        alice.add_plant(Plant("Oak Tree", 100))
        alice.add_plant(FloweringPlant("Rose", 25, "red"))
        # Hacemos que las plantas con flores estén en blooming
        rose = alice.plants[1]
        rose.bloom()
        alice.add_plant(PrizeFlower("Sunflower", 50, "yellow", 10))
        sunflower = alice.plants[2]
        sunflower.bloom()
        manager.add_garden(alice)

        # Huerto de Bob (solo un árbol)
        bob = Garden("Bob")
        bob.add_plant(Plant("Oak Tree", 92))
        manager.add_garden(bob)

        return manager

    @staticmethod
    def cm_to_m(centimeters):
        """Función utilitaria: convierte centímetros a metros."""
        return centimeters / 100.0


# ---------------------------------------------------------------------
# Demostración del sistema
# ---------------------------------------------------------------------
if __name__ == "__main__":
    print("=== Garden Management System Demo ===")

    # Creamos el gestor con los huertos por defecto (Alice y Bob)
    manager = GardenManager.create_with_default_gardens()

    # Obtenemos el huerto de Alice y aplicamos crecimiento
    alice_garden = manager.get_garden("Alice")
    alice_garden.help_grow(1)

    # Generamos el informe del huerto de Alice
    alice_garden.report(manager)
