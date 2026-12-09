import os

TEXT = "Madam Moiselle: drops, 30ml alcohol: orange 5, mandarin 4, bergamot 4, orange blossom 3, Turkish rose 3, jasmine 3, ylang ylang 2, mimosa 2, patchouli 2, white musk 2, vanilla 2, vetiver 1, tonka 1, opoponax 1. Shake; macerate 4 wks dark, filter. Patch-test; bergamot phototoxic."

assert 1 <= len(TEXT) <= 280, f"entry must be 1-280 chars, got {len(TEXT)}"

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
