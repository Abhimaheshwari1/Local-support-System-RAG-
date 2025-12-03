\# Local GenAI Product Support Assistant (RAG + MCP)



A high-performance, \*\*100% FREE\*\*, local Command Line Interface (CLI) assistant. It uses \*\*Retrieval-Augmented Generation (RAG)\*\* to answer product questions and simulates \*\*Model Context Protocol (MCP)\*\* behavior to access real-time tools.



---



\##  Overview



This project satisfies the assignment requirements by building an agent that:

1\.  \*\*RAG:\*\* Ingests documentation from the `data/` folder to answer specific policy/product questions.

2\.  \*\*MCP Tooling:\*\* Integrates a custom Python tool (`get\_current\_time`) to answer real-time queries.

3\.  \*\*Optimization:\*\* Uses \*\*Ollama (Llama 3.2)\*\* and \*\*ChromaDB\*\* locally for zero cost and data privacy.

4\.  \*\*Interface:\*\* A robust CLI that clearly indicates when tools are used vs. when documentation is read.



---



\## Prerequisites \& Setup



\### 1. Install Ollama (The AI Engine)

This project runs entirely on your machine. You do not need OpenAI API keys.

1\.  Download and install \*\*\[Ollama](https://ollama.com)\*\*.

2\.  Open your terminal/command prompt and run these two commands to download the models:

&nbsp;   ```bash

&nbsp;   ollama pull llama3.2

&nbsp;   ollama pull nomic-embed-text

&nbsp;   ```



\### 2. Project Setup

1\.  Ensure Python (3.10 or 3.11) is installed.

2\.  Install the required dependencies:

&nbsp;   ```bash

&nbsp;   pip install -r requirements.txt

&nbsp;   ```



\### 3. Data Setup

Ensure a folder named `data/` exists in the root directory and contains your markdown documentation (e.g., `product\_faqs.md`, `support\_policy.md`).



---



\##  How to Run



1\.  Open your terminal.

2\.  Run the CLI script:

&nbsp;   ```bash

&nbsp;   python cli.py

&nbsp;   ```

3\.  Wait for the `=== SYSTEM READY ===` message.

4\.  Type your question at the prompt `You:`.



---



\## Design Details



\### 1. RAG Architecture (Retrieval-Augmented Generation)

\*   \*\*Vector Database:\*\* \*\*ChromaDB\*\* (Local). It stores the documentation as mathematical vectors.

\*   \*\*Embeddings:\*\* \*\*Nomic-Embed-Text\*\*. A lightweight, high-performance model optimized for retrieval tasks.

\*   \*\*Chunking:\*\* Uses `RecursiveCharacterTextSplitter` (Size: 1000, Overlap: 200) to ensure context is preserved across paragraph breaks.

\*   \*\*Retrieval:\*\* The system fetches the top 3 most relevant chunks based on the user's query.



\### 2. MCP Tool Integration (Model Context Protocol)

While standard MCP requires a Client-Host architecture, this implementation simulates the core \*\*Router Logic\*\* essential to MCP:

\*   \*\*Tool Definition:\*\* A specific function `get\_current\_time` is defined with type hints and docstrings.

\*   \*\*Routing Logic:\*\* The Agent analyzes the user intent (Classify Step) to decide if it needs:

&nbsp;   \*   \*\*SEARCH\_DOCS:\*\* (RAG Tool)

&nbsp;   \*   \*\*GET\_TIME:\*\* (Time Tool)

&nbsp;   \*   \*\*CHAT:\*\* (Pure LLM)

\*   \*\*Feedback:\*\* The CLI explicitly prints `\[Tool Used: Checking Time]` or `\[Tool Used: Reading Manual]` to demonstrate the internal logic.



---



\## Example Queries to Test



Use these queries to verify the deliverables:



| Test Case | Query | Expected Behavior |

| :--- | :--- | :--- |

| \*\*Pure RAG\*\* | "What is the return policy?" | Retrieves info from `data/support\_policy.md`. Shows `\[Tool Used: Reading Manual]`. |

| \*\*Pure Tool\*\* | "current  time in Delhi, What is the price of 1 USD in INR?" | Calls the python function. Shows `\[Tool Used: Checking Time]`. |

| \*\*Routing\*\* | "Hello" | Answers naturally without accessing any tools. |



---



\##  Limitations \& Future Scope



\*   \*\*Environment Variables:\*\* No `.env` file or API keys are required because the model runs locally.

\*   \*\*Windows Encoding:\*\* The document loader has been configured with `encoding='utf-8'` to prevent Windows `charmap` errors.

\*   \*\*Hardware:\*\* Speed depends on your local CPU/GPU.

\*   \*\*Future Scope:\*\*

&nbsp;   \*   Migrate CLI to a Web UI (React or Streamlit).

&nbsp;   \*   Implement a full MCP Client-Server architecture to allow remote tool connections.

&nbsp;   \*   Add "Chat History" memory to support follow-up questions.



---



\*\*Author:\*\* \[Your Name]

\*\*Submission Date:\*\* \[Current Date]

