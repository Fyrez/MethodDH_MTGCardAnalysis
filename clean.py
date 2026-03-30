import pandas as pd

input_file = "Output/atomic_unique_cards.csv"
output_file = "Output/atomic_unique_cards_newline_cleaned.csv"

text_columns = ["name","rulesText", "flavorText"]

df = pd.read_csv(input_file)

# Clean newline artifacts
for col in text_columns:
    if col in df.columns:
        df[col] = df[col].astype(str).str.replace(r"\\n", " ", regex=True)

df = df[["name", "rulesText", "flavorText", "colors"]]

df.to_csv(output_file, index=False)

print(f"Cleaned CSV written to {output_file}")