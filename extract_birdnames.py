from pathlib import Path

import pandas as pd

EXAMPLE_DIR = Path(__file__).parent
DATA_DIR = EXAMPLE_DIR / "data"


def extract_bird_names_inat():
    filepath = DATA_DIR / "inat-taxa" / "VernacularNames-korean.csv"
    df = pd.read_csv(filepath)
    taxa_path = DATA_DIR / "inat-taxa" / "taxa.csv"
    taxa_df = pd.read_csv(taxa_path)
    taxa_df.set_index('id', inplace=True)
    names = set()

    for i, row in df.iterrows():
        taxon_id = row['id']
        taxon = taxa_df.loc[taxon_id]
        if taxon['class'] != 'Aves':
            continue
        if taxon['taxonRank'] != 'species':
            continue
        name = row['vernacularName']
        names.add(name)

    return sorted(names)


def extract_bird_names_nibr():
    filepath = DATA_DIR / "Rpt_2026-02-07_List.xlsx"
    sheet = "Data Sheet"
    df = pd.read_excel(filepath, sheet_name=sheet)
    names = set()
    for i, row in df.iterrows():
        name = row['대표국명']
        if pd.isna(name):
            continue
        names.add(name)
    return sorted(names)


def char_from_names(names):
    chars = set()
    for name in names:
        for char in name:
            if ord(char) < 0xAC00 or ord(char) > 0xD7A3:
                continue
            chars.add(char)
    return sorted(chars)


def extract_bird_names(source="inat"):
    if source == "inat":
        return extract_bird_names_inat()
    elif source == "nibr":
        return extract_bird_names_nibr()
    else:
        raise ValueError(f"Unknown source: {source}")


def write_list_to_file(items, filename, delimiter='\n'):
    with open(EXAMPLE_DIR / filename, 'w', encoding='utf-8') as f:
        f.write(delimiter.join(items))


def main():
    for source in ["inat", "nibr"]:
        names = extract_bird_names(source=source)
        write_list_to_file(names, f"birdnames_{source}.txt")
        # chars = char_from_names(names)
        # write_list_to_file(chars, f"chars_{source}.txt", delimiter='')


if __name__ == "__main__":
    main()
