def ft_seed_inventory(seed_name: str, seed_qnty: int, seed_type: str):
    if seed_type == "packets":
        print(f"{seed_name} seeds: {seed_qnty} packets available")
    elif seed_type == "grams":
        print(f"{seed_name} seeds: {seed_qnty} grams total")
    elif seed_type == "area":
        print(f"{seed_name} seeds: covers {seed_qnty} square meters")
    else:
        print("Unknown unit type")

import sys

ft_seed_inventory(sys.argv[1],int(sys.argv[2]),sys.argv[3])
