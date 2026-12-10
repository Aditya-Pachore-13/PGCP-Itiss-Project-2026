import os

def load_rules(rule_file="rules/rules.conf"):

    rules = {}

    if not os.path.exists(rule_file):
        raise FileNotFoundError(
            f"Rule file not found: {rule_file}"
        )

    with open(rule_file, "r") as f:

        for line in f:

            line = line.strip()

            if not line:
                continue

            if line.startswith("#"):
                continue

            if "=" not in line:
                continue

            key, value = line.split("=")

            rules[key.strip()] = value.strip()

    return rules


if __name__ == "__main__":

    rules = load_rules()

    print("\nLoaded Rules\n")

    for k, v in rules.items():
        print(f"{k} = {v}")
