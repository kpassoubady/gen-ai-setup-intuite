# Hands-On Generative Artificial Intelligence
## Detailed 3-Day Training Outline

All hands-on labs run locally on CPU or Apple Silicon (MPS). No cloud accounts, GPU clusters, or cloud environment administration are required for any lab in this course.

### Daily Schedule Template

| Block | Duration | Notes |
| :---- | :---- | :---- |
| Session 1 (Morning - Part 1) | ~1 hr 45 min | |
| **Morning Break** | **15 min** | |
| Session 2 (Morning - Part 2) | ~1 hr 45 min | |
| **Kahoot Quiz (Morning)** | **10 min** | Quick knowledge check on morning content |
| **Lunch Break** | **45 min** | |
| Session 3 (Afternoon - Part 1) | ~1 hr 45 min | |
| **Evening Break** | **15 min** | |
| Session 4 (Afternoon - Part 2) | ~1 hr 30 min | Wrap-up + Q&A |
| **Kahoot Quiz (Afternoon)** | **10 min** | Quick knowledge check on afternoon content |

Total instructional time per day: ~7 hr 05 min (including both 10-minute Kahoot quizzes)

## DAY 1: Foundations of AI/ML & Generative Architectures

Theme: Build a solid ML and deep learning base, then move into the generative architectures (autoencoders, VAEs, diffusion) that underpin modern generative AI.

### Session 1: Foundations of AI and Machine Learning (1 hr 45 min)
- Welcome, learner introductions, course objectives, lab environment check
- Machine learning vs rule-based programming
- Supervised and unsupervised learning: examples and real-world applications
- ML model development and evaluation: data preprocessing, feature engineering, overfitting, evaluation metrics
- **Hands-on Lab (optional):** Train and evaluate a classifier

### Session 2: Deep Learning Primer (1 hr 45 min)
- Fundamental concepts of deep learning, data types and volumes
- Neural network structures and common architectures
- Optimizers, gradient descent, and backpropagation
- Deep learning frameworks: TensorFlow and PyTorch
- **Optional demo:** TensorFlow Playground
- **Hands-on Lab:** Image classification using PyTorch or TensorFlow

**Kahoot Quiz (Morning):** 10 min, ML and deep learning foundations check

### Session 3: Overview of Generative AI, Part 1 (1 hr 45 min)
- Introduction to Generative AI and its applications
- Basic principles of generative models and their architectural components
- **Demo:** Probabilistic sampling to create simulated data
- Autoencoders and Variational Autoencoders (VAEs): latent space, representation learning, sampling techniques
- **Hands-on Lab:** VAE and Autoencoders, generate fake handwritten digits with a VAE

### Session 4: Overview of Generative AI, Part 2 + Day 1 Wrap-up (1 hr 30 min)
- Diffusion models: introduction and their role in modern generative AI
- **Hands-on Lab:** Generate images using a pre-trained Hugging Face diffusion pipeline (inference only)
- Day 1 recap, Q&A, preview of Day 2

**Kahoot Quiz (Afternoon):** 10 min, generative architectures check

## DAY 2: Advanced NLP, Pre-trained Models & Agentic AI

Theme: Understand language as data, compare pre-trained model architectures, then build agentic workflows on top of solid prompting fundamentals.

### Session 1: NLP - Understanding Language as Data (1 hr 45 min)
- Introduction to NLP techniques and applications
- Tokenization: BPE and WordPiece
- Vectorization: Bag-of-Words and its limitations
- Embeddings: mathematical text representation, modern dense embeddings, similarity search
- **Hands-on Lab:** Find similar documents using modern embedding models

### Session 2: Large Language Models (1 hr 45 min)
- NLP and text generation before pre-trained LLMs
- Pre-trained model overview: BERT (encoder-focused) vs GPT (decoder-focused)
- The Transformer architecture: why it matters and how it works at a high level
- **Demo:** GPT as a probabilistic autoregressive model; a tour of Hugging Face (models, datasets, spaces)
- **Hands-on Lab:** Introduction to BERT and GPT
- The modern LLM landscape: open-weight models, reasoning models, multimodal LLMs, working with LLM APIs

**Kahoot Quiz (Morning):** 10 min, NLP and LLM architectures check

### Session 3: Language Generation Tasks & Prompting Techniques (1 hr 45 min)
- Generative tasks: text completion, dialogue systems, summarization, code generation, prompt refinement
- Prompt and context engineering: zero-shot, few-shot, chain-of-thought, system prompts, structured output
- Responsible prompting: prompt injection, prompt leaking, prompt hijacking, and mitigation strategies
- **Hands-on Lab (no code):** Prompting techniques for summarization, code generation, and text labeling

### Session 4: Agentic AI + Day 2 Wrap-up (1 hr 30 min)
- Tool use and function calling: enabling LLMs to interact with external systems
- Introduction to agentic AI: multi-step reasoning and autonomous task execution
- The ReAct pattern and agentic AI frameworks
- Overview of the Model Context Protocol (MCP) standard
- **Hands-on Lab:** Function calling and building a simple agent using `smolagents` or `LangGraph`
- Day 2 recap, Q&A

**Kahoot Quiz (Afternoon):** 10 min, prompting and agentic AI check

## DAY 3: Fine-Tuning, RAG & Deployment

Theme: Adapt pre-trained models to specific tasks, ground them with retrieval, and prepare them for production deployment.

### Session 1: Adapting Pre-trained Models (1 hr 45 min)
- Transfer learning and full fine-tuning strategies for LLMs
- Cost considerations and catastrophic forgetting
- Using the Hugging Face `transformers` library for fine-tuning
- **Hands-on Lab:** BERT fine-tuning for sentiment analysis and summarization

### Session 2: Parameter-Efficient Fine-Tuning & Sampling (1 hr 45 min)
- Parameter-Efficient Fine-Tuning (PEFT) concepts
- **Hands-on Lab:** Fine-tuning a Small Language Model (SLM) using LoRA
- QLoRA covered as a concept alongside quantization, no hands-on lab (4-bit quantization requires a CUDA GPU)
- Sampling techniques: Temperature, Top-P, Top-K, Beam Search
- **Hands-on Lab:** Customize generative LLM output with sampling parameters

**Kahoot Quiz (Morning):** 10 min, fine-tuning and PEFT check

### Session 3: Retrieval-Augmented Generation (RAG) (1 hr 45 min)
- Chunking strategies and embedding model selection
- Vector databases: FAISS and Chroma (local)
- Agentic RAG: integrating RAG with autonomous agents
- RAG evaluation and observability: LLM-as-a-judge, retrieval quality, answer faithfulness, context relevance
- **Hands-on Lab:** Building an end-to-end RAG pipeline

### Session 4: Deployment Optimization + Capstone + Course Wrap-up (1 hr 30 min)
- Strategies for deploying generative models: quantization, pruning, and distillation (concept only)
- **Capstone Project:** Each learner builds or extends a small project aligned with fine-tuning or agentic workflows, demonstrating prompting, RAG or fine-tuning, and evaluation
- Brief learner demos, course recap, final Q&A

**Kahoot Quiz (Afternoon):** 10 min, RAG and deployment check

## Materials & Setup Checklist

For instructor to send before Day 1:
- Python 3.11+ installed (3.12 recommended)
- VS Code with an AI coding assistant extension (Copilot, Cursor, Windsurf, or Claude Code)
- At least one LLM API key: OpenAI, Google Gemini, or Anthropic Claude (with ~$10 - $20 recommended) credit
- Git installed
- Required packages: `torch`, `tensorflow`, `transformers`, `diffusers`, `peft`, `accelerate`, `smolagents`, `langgraph`, `faiss-cpu` or `chromadb`, `numpy`, `pandas`, `scikit-learn`, `jupyter`
- All labs run on CPU or Apple Silicon (MPS); no cloud accounts or GPU provisioning needed
