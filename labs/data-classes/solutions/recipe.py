from dataclasses import dataclass, field


@dataclass
class Ingredient:
    """One thing that goes into a dish, in grams."""

    name: str
    grams: float


@dataclass
class Recipe:
    """A dish for a number of people."""

    title: str
    people: int
    ingredients: list[Ingredient] = field(default_factory=list)

    def for_people(self, people: int) -> "Recipe":
        """Return a new recipe for another number of people."""
        scaled = [
            Ingredient(one.name, one.grams * people / self.people)
            for one in self.ingredients
        ]
        return Recipe(self.title, people, scaled)


pancakes = Recipe("Pancakes", 4, [Ingredient("flour", 250), Ingredient("milk", 500)])
for recipe in [pancakes, pancakes.for_people(6)]:
    print(recipe.title, "for", recipe.people)
    for ingredient in recipe.ingredients:
        print(f"  {ingredient.name:<8}{ingredient.grams:>6.0f} g")
