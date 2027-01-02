class Plant:

    def __init__(self, name: str, height: float, plant_age: int) -> None:
        self._name = name.capitalize()
        self.stats = self.plant_stats()
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
            self._height = 0.0
        else:
            self._height = height
        if plant_age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            self._age = 0
        else:
            self._age = plant_age

    def show(self) -> None:
        self.stats._show += 1
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")

    def grow(self) -> None:
        self.stats._grow += 1
        self._height += 0.8

    def age(self) -> None:
        self.stats._age += 1
        self._age += 1

    def get_age(self) -> int:
        return self._age

    def get_height(self) -> float:
        return self._height

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {round(self._height)}cm")

    def set_age(self, plant_age: int) -> None:
        if plant_age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = plant_age
            print(f"Age updated: {self._age} days")

    @staticmethod
    def is_older(age: int) -> None:
        print(f"Is {age} days more than a year? -> {age > 365}")

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    class plant_stats:

        def __init__(self) -> None:
            self._grow = 0
            self._age = 0
            self._show = 0

        def show_stats(self) -> None:
            print(f"Stats: {self._grow} grow, {self._age} age, "
                  f"{self._show} show")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._isbloom = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if self._isbloom:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")

    def bloom(self) -> None:
        self._isbloom = True


class Tree(Plant):

    stats: "tree_stats"

    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter
        self.stats = self.tree_stats()

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter}cm")

    def produce_shade(self) -> None:
        self.stats._shade += 1
        print(f"Tree {self._name} now produces a shade of {self._height}cm"
              f" long and {self._trunk_diameter}cm wide.")

    class tree_stats(Plant.plant_stats):

        def __init__(self) -> None:
            super().__init__()
            self._shade = 0

        def show_stats(self) -> None:
            super().show_stats()
            print(f" {self._shade} shade")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, plant_age: int,
                 harvest: str) -> None:
        super().__init__(name, height, plant_age)
        self._harvest_season = harvest
        self._nutritional_value = 0.0

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritional value: {self._nutritional_value:.0f}")

    def grow(self) -> None:
        super().grow()
        self._height += 1.3
        self._nutritional_value += 0.5

    def age(self) -> None:
        super().age()
        self._nutritional_value += 0.5


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self._seeds = 0

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self._seeds}")

    def grow(self, n: int = 1) -> None:
        super().grow()
        self._height += n

    def age(self, n: int = 1) -> None:
        super().age()
        self._age += n

    def bloom(self) -> None:
        super().bloom()
        self._seeds += 42


def show_stats(plant: Plant) -> None:
    plant.stats.show_stats()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    Plant.is_older(30)
    Plant.is_older(400)
    print()

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[statistics for Rose]")
    show_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    print("[statistics for Rose]")
    show_stats(rose)
    print()

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[statistics for Oak]")
    show_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    show_stats(oak)
    print()

    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30)
    sunflower.age(19)
    sunflower.bloom()
    sunflower.show()
    print("[statistics for Sunflower]")
    show_stats(sunflower)
    print()

    print("=== Anonymous")
    anonymous = Plant.anonymous()
    anonymous.show()
    print("[statistics for Unknown plant]")
    show_stats(anonymous)
