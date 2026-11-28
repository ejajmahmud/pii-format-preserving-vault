"""CLI for PII Format-Preserving Vault."""
import argparse
import json
from .core import PiiSurrogateVault


def main():
    parser = argparse.ArgumentParser(description="Mask PII into format-preserving surrogates")
    parser.add_argument("--text", default="Contact bob@corp.io about SSN 123-45-6789")
    args = parser.parse_args()

    v = PiiSurrogateVault()
    masked = v.redact(args.text)
    print(json.dumps({"masked": masked, "rehydrated": v.rehydrate(masked)}, indent=2))


if __name__ == "__main__":
    main()
