<p align="center">
  <img src="assets/project-banner.png" alt="RAG Chatbot with Semantic Memory Banner" width="100%">
</p>

# 🧠 RAG Chatbot with Semantic Memory

A Retrieval-Augmented Generation (RAG) chatbot that remembers previous conversations using semantic search instead of simple keyword matching.

The chatbot stores conversations in SQLite for persistence and FAISS for fast vector similarity search. When a new question is asked, relevant memories are retrieved using Sentence Transformers and provided as context to the LLM, enabling more personalized and context-aware responses.

---

## 🚀 Features

- 💬 Conversational AI powered by Groq Llama 3.3
- 🧠 Semantic memory using Sentence Transformers
- ⚡ Fast vector search with FAISS
- 💾 Persistent chat history using SQLite
- 🔍 Context-aware memory retrieval
- 🎯 Similarity threshold filtering to remove irrelevant memories
- 👤 User-specific memory isolation
- 🔄 Automatic memory loading on application startup
- 🧩 Modular architecture for easy maintenance

---

# 🏗️ Project Architecture

```text
                    User
                      │
                      ▼
                  app.py
                      │
                      ▼
              run_agent() (llm.py)
                      │
      ┌───────────────┴───────────────┐
      ▼                               ▼
Retrieve Similar Memories        Generate Response
(memory.py)                          (Groq)
      │                               │
      ▼                               ▼
Sentence Transformers           Llama 3.3
      │
      ▼
FAISS Vector Search
      │
      ▼
Relevant Memories
      │
      ▼
Context Builder
      │
      ▼
LLM Response
      │
      ▼
Save User + Assistant Messages
(SQLite + FAISS)
```

---

# 📂 Project Structure

```text
rag-chatbot-memory/
│
├── app.py                # Application entry point
├── llm.py                # LLM interaction logic
├── memory.py             # Memory management and vector search
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

---

# ⚙️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Groq API | LLM Inference |
| Llama 3.3 | Language Model |
| Sentence Transformers | Text Embeddings |
| FAISS | Vector Database |
| SQLite | Persistent Storage |
| SQLAlchemy | ORM |
| NumPy | Vector Operations |
| python-dotenv | Environment Variables |

---

# 🔄 Execution Flow

1. User enters a prompt.
2. Prompt is converted into an embedding.
3. FAISS searches for semantically similar memories.
4. Retrieved memories are filtered using:
   - Similarity Threshold
   - User ID
5. Relevant memories are converted into context.
6. Context + User Prompt are sent to Groq.
7. LLM generates a response.
8. User message and assistant reply are stored in:
   - SQLite Database
   - FAISS Vector Store
9. Future conversations can retrieve these memories.

---

# 🧠 How Memory Works

Instead of matching exact words, the chatbot compares the **meaning** of the current prompt with previous conversations.

Example:

User:

```
My favourite sport is cricket.
```

Later:

```
Which game do I enjoy the most?
```

Even though the wording is different, semantic search retrieves the earlier memory because both sentences have similar meaning.

---

# 🔍 Semantic Search Pipeline

```text
User Prompt
      │
      ▼
Sentence Transformer
      │
      ▼
384-Dimensional Embedding
      │
      ▼
FAISS Similarity Search
      │
      ▼
Distance Threshold Filter
      │
      ▼
User Filter
      │
      ▼
Relevant Memories
```

---

# 📦 Installation

Clone the repository

```bash
git clone https://github.com/BytewithSai/rag-chatbot-memory.git
```

Move into the project

```bash
cd rag-chatbot-memory
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate

Windows

```bash
.venv\Scripts\activate
```

Linux / Mac

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```text
GROQ_API_KEY=your_api_key
```

Run

```bash
python app.py
```

---

# 📸 Example Conversation

```
You:
My favourite programming language is Python.

Jarvis:
That's great! I'll remember that.

You:
Which programming language do I like?

Jarvis:
Based on our previous conversation, your favourite programming language is Python.
```

---

# 💡 Future Improvements

- Web interface using Streamlit or FastAPI
- Authentication system
- Multi-user login
- Long-term memory summarization
- Hybrid Search (Keyword + Semantic)
- Conversation history visualization
- Memory editing and deletion
- Docker deployment

---

# 🎯 Learning Outcomes

This project demonstrates understanding of:

- Retrieval-Augmented Generation (RAG)
- Vector Embeddings
- Semantic Search
- FAISS
- Sentence Transformers
- LLM Integration
- Context Injection
- Prompt Engineering
- SQLAlchemy
- SQLite
- AI Application Architecture

---

# 📄 License

This project is intended for educational and portfolio purposes.

---

## 👨‍💻 Author

**Sai Prakash Reddy**

Building AI applications while learning Generative AI Engineering.