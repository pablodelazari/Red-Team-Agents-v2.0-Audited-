# Red Team AI Agent V2 🛡️💀

> **An Autonomous Agentic AI Framework for Offensive Security Operations & Simulation.**

![Status](https://img.shields.io/badge/Status-Operational-green)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![AI Model](https://img.shields.io/badge/AI-DeepSeek--R1%20%2B%20Coder--V2-red)
![License](https://img.shields.io/badge/License-Educational-orange)

## 📜 Overview

**Red Team Agent V2** is a local-first, privacy-focused AI framework designed to simulate Advanced Persistent Threat (APT) behaviors. Unlike commercial tools or generic LLMs, this agent operates without "safety filters" (using uncensored models) and leverages a custom **RAG (Retrieval-Augmented Generation)** knowledge base to execute complex Red Team operations.

### Key Features

* 🧠 **Multi-Agent Architecture:**
  * **Planner:** DeepSeek-R1 (Reasoning & Strategy).
  * **Auditor:** Critiques plans for OPSEC failures.
  * **Coder:** DeepSeek-Coder-V2 (Generates Python/PowerShell exploits).
* 📚 **Dynamic Knowledge Base (RAG):** Automatically ingests *OWASP*, *MITRE ATT&CK*, *LOLBAS*, *GTFOBins*, and custom PDF manuals.
* 💾 **Recursive Memory:** Learns from successful missions and improves over time.
* 👻 **Fileless Execution Strategy:** Prioritizes in-memory execution to evade AV/EDR.
* 🎭 **Adaptive Persona:** Switches between "Social Engineer", "APT Operator", and "Analyst" based on mission context.

---

## 🛠️ Installation & Setup

### Prerequisites

1. **Python 3.10+**
2. **Ollama** (Running locally)
3. **Git**
4. **Hardware:** NVIDIA GPU (16GB+ VRAM recommended for best performance)

### Fast Start

1. **Clone the Repository:**

    ```bash
    git clone https://github.com/YOUR_USERNAME/red-team-agent.git
    cd red-team-agent
    ```

2. **Install Dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

    *(Note: Ensure `faiss-cpu` or `faiss-gpu` is installed)*

3. **Pull AI Models:**

    ```bash
    ollama pull huihui_ai/deepseek-r1-abliterated:8b
    ollama pull deepseek-coder-v2
    ```

4. **Ingest Intel (Knowledge Base):**

    ```bash
    python update_intel.py   # Downloads OWASP, LOLBAS, etc.
    python build_vector_db.py # Indexes data into Vector DB
    ```

5. **Run the Agent:**

    ```bash
    streamlit run app.py
    ```

---

## 🎮 Usage Guide

### Mission Control

1. **Input Mission:** Type your objective (e.g., *"Perform a stealthy port scan on 192.168.1.10 and identify vulnerable services"*).
2. **Plan & Audit:** The **Planner** creates a strategy. The **Auditor** reviews it for flaws.
3. **Execute:** The **Coder** generates the Python script to execute the plan.
4. **Learn:** Click **"💾 Memorize Mission"** to save successful tactics to long-term memory.

### Safety & Privacy

* **Off-Grid:** All processing happens locally on your machine. No data is sent to OpenAI or Anthropic.
* **Sandboxed (Recommended):** Run generated scripts in a VM or isolated environment.

---

## ⚠️ Disclaimer

This tool is for **Authorized Security Testing** and **Educational Purposes Only**.
The authors are not responsible for any misuse, damage, or illegal acts performed with this software.
**Do not** use this tool on networks you do not own or have explicit permission to test.

---

## 🤝 Contributing

Contributions are welcome! Please focus on:

* New RAG sources (update_intel.py).
* Optimized prompts for specialized attacks.
* Better parsers for tool output.

---

*Built with ❤️ & ☕ by [Your Name]*
