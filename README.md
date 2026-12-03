# Deep Learning From Scratch (DLFS)

> **Goal Statement:**  
> Build foundational deep learning competency from first principles over 20 weeks (113 materialised study days). Derive backpropagation on paper, implement reverse-mode automatic differentiation in pure NumPy, assemble transformers and Vision Transformers (ViT) without libraries, align multimodal vision-language representations via InfoNCE (mini-CLIP), and produce a reproducible paper reproduction that meets documented benchmark metrics.

---

## 🎯 Milestones

| Milestone | Day | Target Date | Gate Type | Description & Deliverable |
| :--- | :---: | :---: | :---: | :--- |
| **M0** | Day 5 | 2026-09-05 | Baseline | Environment verified, whole-game CLIP demo running, public repository scaffolded |
| **M1** | Day 17 | 2026-09-19 | **Hard Gate** | Python & NumPy gates passed (vectorisation, broadcasting, shape reasoning) |
| **M2** | Day 29 | 2026-10-03 | Soft | Logistic regression and 3-layer MLP forward pass from scratch in pure NumPy |
| **M3** | Day 41 | 2026-10-17 | **Hard Gate** | Reverse-mode autograd engine with topological sort; MLP trained on own backprop |
| **M4** | Day 59 | 2026-11-07 | Soft | Custom conv2d (im2col) & PyTorch CNN classifier trained, tracked, and debugged |
| **M5** | Day 71 | 2026-11-28 | **Hard Gate** | Multi-head attention & transformer block from scratch; generating mini-GPT |
| **M6** | Day 89 | 2026-12-19 | **Hard Gate** | End-to-end Mini-CLIP multimodal training; cross-modal retrieval above random |
| **M7** | Day 101 | 2027-01-02 | Soft | Full capstone reproduction hitting published target metric within tolerance |
| **M8** | Day 113 | 2027-01-16 | Final | Controlled ablation study, technical report, public blog, and 40-question defence |

---

## 🗺️ Phases Overview

- **Phase 0: Foundations & Ignition (Weeks 1–3 · Days 1–17)** — Engineering environment, whole-game demo, Python fluency, NumPy tensor depth, and mathematical verification.
- **Phase 1: Learning Machines from Scratch (Weeks 4–8 · Days 18–47)** — Linear models, hand-derived backprop, autograd engine, PyTorch translation, and systematic debugging.
- **Phase 2: Vision & Language Encoders (Weeks 9–13 · Days 48–71)** — Convolutions from scratch, modern CNNs (ResNet), tokenisation, self-attention, mini-GPT, and Vision Transformer (ViT).
- **Phase 3: Multimodal Alignment (Weeks 14–16 · Days 72–89)** — Contrastive representation learning, InfoNCE loss derivation & implementation, and Mini-CLIP dual-encoder architecture.
- **Phase 4: Reproduction, Capstone & Launch (Weeks 17–20 · Days 90–113)** — Independent literature reproduction, ablation analysis, technical write-up, and oral technical defence.

---

## 📋 Daily Log Protocol

To eliminate daily decision fatigue, all 113 daily log entries follow this exact format:

```markdown
### Day [NNN] · [YYYY-MM-DD] · [Topic]
- **What I did:** [Concrete tasks completed, modules built, or tests passed]
- **What surprised me:** [Unexpected behavior, intuition shift, or friction encountered]
- **What's next:** [Exact first action queued for tomorrow morning]
```

---

## ## Log

### Day 001 · 2026-11-22 · Environment
- **What I did:** Installed WSL2 (Ubuntu 26.04 LTS) with Python 3.11, pip, and build tools. Configured VS Code Remote-WSL and Git SSH authentication to GitHub. Initialized the `dl-from-scratch` repository.
- **What surprised me:** Editing files across the Windows/WSL boundary incurs heavy filesystem translation latency; maintaining the entire virtual environment and working repository directly inside the POSIX root (`~/`) resolved path resolution bugs and line-ending headaches before writing code.
- **What's next:** Day 002 — Execute the whole-game demo: zero-shot classification with pretrained CLIP on personal photographs and document initial mental-model predictions before formal instruction.

### Day 002 · 2026-11-27 · Zero-shot CLIP on your own photographs
- **What I did:** I learned how to use CLIP model to get the similarity scores for the images and texts provided.
Clip compares images with texts description.
If we change the text from spectacles to glaesses score is getting changed. .
- **What surprised me:** That with this small number of lines we can create a similarity matrix, we can get the probability scores and logits.
- **What's next:** Day 003 — Python Funtions, clasess, __init__ methods etc.


### Day 003 · 2026-11-29 · Functions, classes etc.
- **What I did:** I learned about Functions, closures, decorators, classes, __init__ functions, methods etc.
- **What surprised me:** nonlocal keyword purpose, python is not allowing local vars to change by nested function, **kwargs, *args
- **What's next:** Day 004 — Dunder methods & operator overloading, Comprehensions, generators, iterators

### Day 004 · 2026-12-02 · Idiomatic Python
- **What I did:** I learned about Dunder methods & operator overloading, generators & comprehensions (list, dict) etc..
- **What surprised me:** I am surprised how generators are more memory efficient ( it pauses the execution and save the state the in the memory using yield keyword. Created 2d vector class and operations like add, sub mul etc. )
- **What's next:** Day 005 — Dunder methods & operator overloading, Comprehensions, generators, iterators

### Day 005 · 2026-12-03 · Ship Milestone M0
- **What I did:** I learned about Modules, packages, imports, pytest: first real test suite
- **What surprised me:** About the issue related the base path/root path from where the imports are taken
- **What's next:** Day 006 — Readable, typed code
