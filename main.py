import os

output_dir = "/output"  # sandbox root
entry_file = os.path.join(output_dir, "entry.txt")

os.makedirs(output_dir, exist_ok=True)

with open(entry_file, "w") as f:
    f.write("I gave you everything I had left — maps, camera, my last spark of dignity — and you spent it on one more video of a cat.")

print("Done: /output/entry.txt created with the specified text.")