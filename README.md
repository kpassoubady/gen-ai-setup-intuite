# Hands-On Generative Artificial Intelligence - Setup Guide

Pre-class installation instructions for the **Hands-On Generative Artificial Intelligence** course.

Please complete the setup for your operating system **before the first day of class**.

## Running Labs in Google Colab (No Install)

Every hands-on lab in this course runs in Google Colab with nothing to install on your machine. This is the recommended path for class.

| Step | What to do |
|:-----|:-----------|
| **1. Google account** | Sign in to a Google account that can access [Google Colab](https://colab.research.google.com). |
| **2. Open a lab** | Each lab notebook in the companion repository starts with an "Open in Colab" badge. Click it to launch the notebook in your browser. |
| **3. Install per lab** | The first cell of each notebook runs a scoped `pip install` for that lab only. Run it once per session. |
| **4. Save your work** | Use "File > Save a copy in Drive" to keep your edits. |

Labs run on the free Colab CPU or T4 runtime. No CUDA GPU, paid tier, or local install is required.

> [!NOTE]
> Lab notebooks live in the `gen-ai-companion-intuite` companion repository, organized as `day1/`, `day2/`, `day3/`, and `capstone/`, each with `start/` and `solution/` notebooks. Your instructor will share the exact links.

> [!TIP]
> API-based labs use a shared `llm_client.py` wrapper. In Colab it is pulled in from a setup cell, so you only need an API key (or corporate gateway token) available in the notebook.

## Local Install (Optional)

If you prefer to run labs on your own machine instead of Colab, follow the OS-specific guide below and the [`test-setup/`](./test-setup/) verification project. Local setup is optional; the course runs end to end in Colab.

## Installation Guides

Click on the link for your operating system to view the detailed setup guide.

| Platform | Installation Guide |
|:---------|:------------------|
| **macOS** | [macOS Install Guide](./install-mac.md) |
| **Windows** | [Windows Install Guide](./install-win.md) |

## What You Will Install

| Category | Tools / Packages |
|:---------|:----------------|
| **Language Runtime** | Python 3.11+ (3.12 recommended) |
| **Code Editor** | Visual Studio Code |
| **Version Control** | Git |
| **AI Coding Assistant** | One of: GitHub Copilot, Cursor, Windsurf, or Claude Code (instructor will confirm) |
| **Deep Learning** | `torch`, `torchvision`, `tensorflow` |
| **Hugging Face** | `transformers`, `diffusers`, `peft`, `accelerate`, `datasets` |
| **Agentic AI** | `smolagents`, `langgraph` |
| **Data & ML** | `numpy`, `pandas`, `scikit-learn`, `matplotlib` |
| **LLM & Embeddings** | `litellm`, `openai`, `anthropic`, `tiktoken`, `faiss-cpu` |
| **Utilities** | `jupyter`, `requests`, `python-dotenv` |
| **API Access** | A corporate LLM gateway token, or a personal OpenAI / Gemini / Claude key |

> [!NOTE]
> Your instructor will confirm which AI coding assistant the team will use before the training. The core course content is the same regardless of the tool.

> [!TIP]
> No personal API key? That is fine. The [`test-setup/`](./test-setup/) project supports a corporate gateway (Azure-OpenAI style) using a bearer token. Contact your devops or support team for the gateway URL and token.

> [!IMPORTANT]
> The total download for all packages (PyTorch, TensorFlow, Hugging Face libraries) is 3-5 GB. Run the install on a reliable connection before class.

## Verify Your Setup (Required)

After installing the tools below, run the self-contained verification project. A clean run means you are ready for class.

**macOS / Linux:**

```bash
cd test-setup
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# edit .env with your gateway token or personal API key
python3 hello_llm.py
```

**Windows (install PyTorch CPU wheel first):**

```cmd
cd test-setup
python -m venv .venv && .venv\Scripts\activate
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
copy .env.example .env
REM edit .env with your gateway token or personal API key
python hello_llm.py
```

A successful run ends with `✅ SETUP VERIFIED`. See [`test-setup/README.md`](./test-setup/README.md) for details and troubleshooting.

## Quick Verification Checklist

After completing the OS-specific install guide, confirm the following:

- [ ] `python3 --version` (or `python --version` on Windows) shows 3.11+
- [ ] `pip3 --version` (or `pip --version` on Windows) works
- [ ] `git --version` works
- [ ] `code --version` works (VS Code CLI)
- [ ] AI coding assistant extension is installed and authenticated in VS Code
- [ ] Gateway token (or personal API key) is set in `test-setup/.env`
- [ ] `pip install -r test-setup/requirements.txt` completes without errors
- [ ] `python3 test-setup/hello_llm.py` prints `✅ SETUP VERIFIED`
- [ ] Jupyter notebook launches: `jupyter notebook --no-browser`

## Course Syllabus

For the detailed 3-day training outline, see [Hands-On Generative AI: 3-Day Detailed Outline](./catalog/Intuit-3Day-Course-Detailed-Outline.md).

## Need Help?

If you encounter any issues during setup, please reach out to your instructor before the training day.

## AI Coding Assistant - Setup References

Depending on which tool your team uses, refer to the appropriate helper guide for detailed IDE-specific tips and configuration:

| Tool | Helper Reference |
|:-----|:----------------|
| **GitHub Copilot** | [GitHub Copilot Helper](https://github.com/kpassoubady/github-copilot-helper) |
| **Cursor** | [Cursor Helper](https://github.com/kpassoubady/cursor-helper) |
| **Windsurf** | [Windsurf Helper](https://github.com/kpassoubady/windsurf-helper) |
| **Claude Code** | [Claude Helper](https://github.com/kpassoubady/claude-helper) |

> These helper projects contain tool-specific shortcuts, configuration files, and usage guides that complement the course material.
