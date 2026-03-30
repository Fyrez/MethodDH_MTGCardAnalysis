import pandas as pd
import ijson

atomic_names = set()
with open("Input/AtomicCards.json", "rb") as f:
    for card_name, _ in ijson.kvitems(f, "data"):
        atomic_names.add(card_name)


print(f"Loaded {len(atomic_names)} names")

# Get FlavorTexts/RulesTexts from cards.csv, while Comparing Names to AtomicCards.json(without all Texts but guaranteed Unique Names)
df = pd.read_csv(
    "Input/cards.csv",
    usecols=["name", "text", "flavorText", "colors"]
)
df = df[df["name"].isin(atomic_names)]

# Restructuring and final check for duplicates
df = df.rename(columns={"text": "rulesText"})
df = df[["name", "rulesText", "flavorText", "colors"]]
df = df.drop_duplicates(subset=["name"])




output_file = "Output/atomic_unique_cards.csv"
df.to_csv(output_file, index=False)

print(f"Written {len(df)} rows to {output_file}")