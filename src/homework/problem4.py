import os
import re

MODE1_PATTERN = re.compile(r"^\s*1\s+(-?\d+(?:\.\d+)?)\s")


def resolve_path(filename):
    """Return filename if it exists as given; otherwise look for it in the
    'data' folder next to this script, so the function works from any folder."""
    if os.path.exists(filename):
        return filename
    script_dir = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(script_dir, "data", filename)
    if os.path.exists(candidate):
        return candidate
    return filename


def problem4(log_filename, result_filename):
    log_path = resolve_path(log_filename)

    with open(log_path, "r", encoding="utf-8", errors="replace") as log_file:
        lines = log_file.read().splitlines()

    results = []
    current_ligand = None
    waiting_for_mode1 = False

    for line in lines:
        if line.startswith("loading ligand:"):
        
            ligand_file = line.split(":", 1)[1].strip()
        
            current_ligand = os.path.splitext(os.path.basename(ligand_file))[0]
        
            waiting_for_mode1 = False
        
        elif "Docking performed" in line and current_ligand is not None:
        
            waiting_for_mode1 = True
        
        elif waiting_for_mode1:
        
            match = MODE1_PATTERN.match(line)
        
            if match:
                results.append((current_ligand, match.group(1)))
                waiting_for_mode1 = False

    with open(result_filename, "w", encoding="utf-8") as result_file:
        result_file.write("sequence,docking_score\n")
        for ligand, affinity in results:
            result_file.write(f"{ligand},{affinity}\n")

    print(f"Wrote {len(results)} ligands to {result_filename}")



problem4("output23", "result.csv")
