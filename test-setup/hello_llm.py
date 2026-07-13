"""
Hello LLM — pre-class setup verification.

Checks that all course packages are importable and your environment can reach
the LLM and get a real response. A clean run here means you are ready for Day 1.

Steps:
1. Copy .env.example to .env and fill in your values
       macOS/Linux:  cp .env.example .env
       Windows:      copy .env.example .env
2. Install dependencies
       pip install -r requirements.txt
3. Run this script
       python3 hello_llm.py        (Windows: python hello_llm.py)
"""

import sys
import importlib

from llm_client import get_completion_full, show_config

# (import_name, pip_name) pairs checked in step 1
REQUIRED_PACKAGES = [
    ("torch", "torch"),
    ("torchvision", "torchvision"),
    ("tensorflow", "tensorflow"),
    ("transformers", "transformers"),
    ("diffusers", "diffusers"),
    ("peft", "peft"),
    ("accelerate", "accelerate"),
    ("datasets", "datasets"),
    ("smolagents", "smolagents"),
    ("langgraph", "langgraph"),
    ("numpy", "numpy"),
    ("pandas", "pandas"),
    ("sklearn", "scikit-learn"),
    ("matplotlib", "matplotlib"),
    ("faiss", "faiss-cpu"),
    ("litellm", "litellm"),
    ("openai", "openai"),
    ("anthropic", "anthropic"),
    ("jupyter", "jupyter"),
]


def check_packages():
    missing = []
    for import_name, pip_name in REQUIRED_PACKAGES:
        try:
            importlib.import_module(import_name)
            print(f"  OK  {pip_name}")
        except ImportError:
            print(f"  MISSING  {pip_name}")
            missing.append(pip_name)
    return missing


def main():
    print("=" * 60)
    print("Hands-On Generative AI — Setup Verification")
    print("=" * 60)

    print("\n[1/3] Package imports")
    missing = check_packages()
    if missing:
        print(f"\n❌ {len(missing)} package(s) missing.")
        print("Re-run:  pip install -r requirements.txt")
        print("Then run this script again.")
        sys.exit(1)
    print("All packages found.")

    print("\n[2/3] LLM configuration")
    show_config()

    print("\n[3/3] Live LLM call (tier='mini')")
    try:
        response = get_completion_full(
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Reply with a one-sentence hello for a class setup test."},
            ],
            tier="mini",
            max_tokens=50,
        )
    except Exception as err:  # noqa: BLE001 — surface any setup failure clearly
        print("\n❌ SETUP FAILED — the LLM call did not succeed.\n")
        print(f"Error: {type(err).__name__}: {err}\n")
        print("Checklist:")
        print("  - Did you copy .env.example to .env and fill in real values?")
        print("  - Is LLM_PROVIDER set to the provider you have access to?")
        print("  - For the gateway: are AZURE_API_BASE and AZURE_AD_TOKEN correct?")
        print("  - Did 'pip install -r requirements.txt' complete without errors?")
        sys.exit(1)

    content = response.choices[0].message.content
    usage = response.usage

    print(f"Response: {content}")
    print(f"Tokens:   {usage.prompt_tokens} in + {usage.completion_tokens} out")

    print("\n" + "=" * 60)
    print("✅ SETUP VERIFIED. You are ready for Day 1!")
    print("=" * 60)


if __name__ == "__main__":
    main()
