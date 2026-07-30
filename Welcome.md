# Welcome to Hands-On Generative Artificial Intelligence!

To ensure a smooth and productive learning experience, please complete the setup before class.

## 📋 Course Overview

Hands-On Generative Artificial Intelligence is a 3-day instructor-led training covering the full arc of generative AI: foundations and architectures, advanced NLP and agentic AI, and fine-tuning, RAG, and deployment. See the detailed outline here: [Hands-On Generative AI: 3-Day Detailed Outline](https://github.com/kpassoubady/gen-ai-setup-intuite/blob/main/catalog/Intuit-3Day-Course-Detailed-Outline.md).

All hands-on labs run in Google Colab, so no local install is required to follow along. Labs use a shared, provider-agnostic `llm_client.py` wrapper (via litellm) so you can use OpenAI, Gemini, Claude, or a corporate gateway token without changing any code.

## 🛠️ Pre-Class Setup (Required)

**Recommended path: Google Colab (no install).** Sign in to a Google account that can access [Google Colab](https://colab.research.google.com). Each lab notebook in the companion repository starts with an "Open in Colab" badge; opening it and running the first cell (a scoped `pip install` for that lab) is all the setup you need.

**Optional path: Local install.** If you prefer to run labs on your own machine, follow the [Installation Guide](https://github.com/kpassoubady/gen-ai-setup-intuite/blob/main/install-mac.md) (macOS) or [Windows Install Guide](https://github.com/kpassoubady/gen-ai-setup-intuite/blob/main/install-win.md). OS-specific instructions cover Python, VS Code, Git, and an AI coding assistant.

| Category | Tools / Packages |
|:---------|:------------------|
| **Language Runtime** | Python 3.11+ (3.12 recommended) |
| **Code Editor** | Visual Studio Code |
| **Version Control** | Git |
| **AI Coding Assistant** | One of: GitHub Copilot, Cursor, Windsurf, or Claude Code (instructor will confirm) |
| **Deep Learning** | `torch`, `torchvision`, `tensorflow` |
| **Hugging Face** | `transformers`, `diffusers`, `peft`, `accelerate`, `datasets` |
| **Agentic AI** | `smolagents`, `langgraph` |
| **Data & ML** | `numpy`, `pandas`, `scikit-learn`, `matplotlib` |
| **LLM & Embeddings** | `litellm`, `openai`, `anthropic`, `tiktoken`, `faiss-cpu` |
| **API Access** | A corporate LLM gateway token, or a personal OpenAI / Gemini / Claude key |

If you choose the local install path, run the self-contained verification project at [`test-setup/`](https://github.com/kpassoubady/gen-ai-setup-intuite/tree/main/test-setup) after installing. It makes one live LLM call and confirms your environment works end to end before class.

## ✅ Checklist Before Class

- [ ] Sign in to a Google account with access to Google Colab
- [ ] (Local install only) Install Python 3.11+, VS Code, and Git per the [Installation Guide](https://github.com/kpassoubady/gen-ai-setup-intuite/blob/main/install-mac.md)
- [ ] (Local install only) Install and authenticate your AI coding assistant extension in VS Code
- [ ] Have a corporate LLM gateway token, or a personal OpenAI / Gemini / Claude API key, ready
- [ ] (Local install only) Copy `test-setup/.env.example` to `test-setup/.env` and set your gateway token or API key
- [ ] (Local install only) Run `python3 test-setup/hello_llm.py` and confirm it prints `✅ SETUP VERIFIED`

## 📚 Quick Links

| Resource | Link |
|:---------|:-----|
| Course Catalog | [Hands-On Generative AI: 3-Day Detailed Outline](https://github.com/kpassoubady/gen-ai-setup-intuite/blob/main/catalog/Intuit-3Day-Course-Detailed-Outline.md) |
| Installation Guide (macOS) | [install-mac.md](https://github.com/kpassoubady/gen-ai-setup-intuite/blob/main/install-mac.md) |
| Installation Guide (Windows) | [install-win.md](https://github.com/kpassoubady/gen-ai-setup-intuite/blob/main/install-win.md) |
| Verification Project | [test-setup/](https://github.com/kpassoubady/gen-ai-setup-intuite/tree/main/test-setup) |
| Setup README | [README.md](https://github.com/kpassoubady/gen-ai-setup-intuite/blob/main/README.md) |

## 🆘 Need Help?

If you encounter any issues during setup, please don't hesitate to reach out before the training day.

Looking forward to seeing you in class! 🚀
