class Plant:

    def __init__(self, name: str, height: float, plant_age: int) -> None:
        self.name = name.capitalize()
        self.height = height
        self.plant_age = plant_age

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self.plant_age}"
              " days old")

    def grow(self) -> None:
        self.height += 0.8
        self.show()

    def age(self) -> None:
        self.plant_age += 1


if __name__ == "__main__":
    plant = Plant("Rose", 25.0, 23)
    print("=== Garden Plant Growth ===")
    initial_size = plant.height
    plant.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        plant.age()
        plant.grow()
    print("Growth this week: "
          f"{round(plant.height - initial_size, 1)}cm")
