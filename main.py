import os
sentence = "Pour sizzling chili-garlic oil over the noodles and crown them with a jammy six-minute egg, so crisp heat, fragrant garlic and silky golden yolk make every strand restaurant-rich."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(sentence)
print(sentence)
