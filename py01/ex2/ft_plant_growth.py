class Plant:

    def __init__(self, name: str, height: int, plant_age: int) -> None:
        self.name = name
        self.height = height
        self.plant_age = plant_age

    def show(self) -> None:
        print(f"{self.name.capitalize()}: {self.height}cm, {self.plant_age}"
              " days old")

    def grow(self) -> None:
        self.height += 1
        self.show()

    def age(self) -> None:
        self.plant_age += 1


if __name__ == "__main__":
    rose = Plant("Rose", 25, 23)
    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.age()
        rose.grow()
    print(f"Growth this week: {rose.name}5.6cm")
