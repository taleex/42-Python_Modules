class Plant:

    def __init__(self, name: str, height: float, plant_age: int) -> None:
        self._name = name.capitalize()
        if height >= 0:
            self._height = height
        else:
            self._height = 0.0
            print(f"{self._name}: Error, height can't be negative\n"
                  "Height update rejected")
        if plant_age >= 0:
            self._plant_age = plant_age
        else:
            self._plant_age = 0
            print(f"{self._name}: Error, age can't be negative\n"
                  "Age update rejected")

    def show(self) -> None:
        print(f"{self._name}: {round(self._height, 1)}cm, {self._plant_age}"
              " days old")

    def grow(self) -> None:
        self._height += 0.8
        self.show()

    def age(self) -> None:
        self._plant_age += 1

    def get_age(self) -> int:
        return self._plant_age

    def get_height(self) -> float:
        return self._height

    def set_height(self, height: float) -> None:
        if height >= 0:
            self._height = height
            print(f"Height updated: {round(self._height)}cm")
        else:
            print(f"{self._name}: Error, height can't be negative\n"
                  "Height update rejected")

    def set_age(self, plant_age: int) -> None:
        if plant_age >= 0:
            self._plant_age = plant_age
            print(f"Age updated: {self._plant_age} days")
        else:
            print(f"{self._name}: Error, age can't be negative\n"
                  "Age update rejected")


if __name__ == "__main__":
    plant = Plant("Rose", 15.0, 10)
    print("=== Garden Security System ===")
    print("Plant created: ", end="")
    plant.show()
    print()
    plant.set_height(25.0)
    plant.set_age(30)
    print()
    plant.set_height(-25.0)
    plant.set_age(-30)
    print()
    print("Current state: ", end="")
    plant.show()
