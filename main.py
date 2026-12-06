"""Write one Indonesian recipe to /output/entry.txt.

The entry is assembled from a small ingredient table and a step
list so the amounts and the cooking order stay easy to audit.
Only the standard library is used.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

HEADER = "Nasi Goreng Ayam, Java. Serves 2. 25 minutes."
TASTE_LINE = (
    "Chilled rice turns glossy and smoky in kecap manis, "
    "with crisp chicken and soft egg."
)

INGREDIENTS = [
    "400g day-old jasmine rice",
    "150g chicken thigh, 1cm strips",
    "2 eggs",
    "3 tbsp oil",
    "4 shallots, sliced",
    "3 garlic cloves, minced",
    "2 red chilies, sliced",
    "1 tsp terasi",
    "3 tbsp kecap manis",
    "1 tbsp soy sauce",
    "1 tsp white pepper",
    "1/2 tsp salt",
    "2 spring onions, sliced",
    "20g kerupuk",
    "1/2 cucumber",
]

STEPS = [
    "Break up rice clumps with wet hands.",
    "High heat in a wok: fry chicken in 2 tbsp oil 4 min until edges crisp; set aside.",
    "Fry shallots, garlic, chili and terasi in the rest of the oil 2 min until fragrant and pale gold.",
    "Add rice, chicken, kecap manis, soy sauce, pepper, salt. Toss 3 min until glossy and lightly charred.",
    "Push rice aside, scramble eggs 1 min until just set, fold in spring onions.",
    "Serve with cucumber and kerupuk. Done when grains smell smoky-sweet and feel dry, not wet.",
]

CLOSING = "Leftovers keep 1 day chilled, but the char fades overnight."


def build_entry() -> str:
    ingredient_line = "Ingredients: " + "; ".join(INGREDIENTS) + "."
    numbered = [f"{index}. {step}" for index, step in enumerate(STEPS, start=1)]
    lines = [HEADER, TASTE_LINE, ingredient_line, *numbered, CLOSING]
    return "\n".join(lines)


def main() -> None:
    text = build_entry()
    assert 1 <= len(text) <= 1000, f"entry must be 1..1000 characters, got {len(text)}"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
