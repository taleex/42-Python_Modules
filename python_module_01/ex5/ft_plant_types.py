class Plant:

    def __init__(self, name: str, height: float, plant_age: int) -> None:
        self._name = name.capitalize()
        if height < 0:
            self._height = 0.0
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height

        if plant_age < 0:
            self._age = 0
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = plant_age

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")

    def grow(self) -> None:
        self._height += 0.8

    def age(self) -> None:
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


class Flower(Plant):
    def __init__(self, name, height, plant_age, color) -> None:
        super().__init__(name, height, plant_age)
        self._color = color
        self._isbloom = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if (self._isbloom):
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")

    def bloom(self):
        print(f"[asking the {self._name} to bloom]")
        self._isbloom = True


class Tree(Plant):
    def produce_shade(self):
        pass


class Vegetable(Plant):
    pass


if __name__ == "__main__":
    flower = Flower("ROse", 23, 10, "yellow")
    print("=== Garden Plant Types ===")
    flower.show()
    flower.bloom()
    flower.show()
