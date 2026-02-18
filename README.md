<h1 align="center"> AI Research Agent</h1>

<p align="center">
Tool-augmented research assistant built with <b>LangChain 1.x</b>, <b>Gemini</b>, and <b>DuckDuckGo Search</b>.
</p>

<hr>

<h2> Project Overview</h2>

<p>
This project implements a <b>tool-calling AI research agent</b> capable of:
</p>

<ul>
  <li>Understanding complex research questions</li>
  <li>Deciding when to use external tools</li>
  <li>Performing live web search</li>
  <li>Synthesizing grounded responses via Gemini</li>
  <li>Returning fully structured JSON output</li>
</ul>

<p>
It demonstrates modern <b>LangChain + LangGraph agent architecture</b> with structured validation using Pydantic.
</p>

<hr>

<h2> Features</h2>

<ul>
  <li> Tool-calling agent runtime</li>
  <li> DuckDuckGo web search integration</li>
  <li> Gemini LLM synthesis</li>
  <li> Structured Pydantic output</li>
  <li> Timestamp injection</li>
  <li> Clean JSON responses</li>
  <li> Free-tier compatible (Gemini)</li>
</ul>

<hr>

<h2> Architecture</h2>

<pre>
User Query
   ↓
Agent Runtime
   ↓
Tool Routing
   ↓
DuckDuckGo Search
   ↓
Gemini Synthesis
   ↓
Raw JSON
   ↓
Fence Removal
   ↓
JSON Extraction
   ↓
Pydantic Validation
   ↓
Timestamp Injection
   ↓
Clean Structured Output

</pre>

<hr>

<h2> Project Structure</h2>

<pre>
First_Agent/
│
├── main.py              # Agent runtime + structured output
├── tools.py             # Tool definitions (DuckDuckGo search)
├── requirements.txt    # Dependencies
├── .env                # API keys
└── README.md           # Documentation
</pre>

<hr>

<h2> Environment Setup</h2>

<h3>1️ Create Virtual Environment</h3>

<pre>
python -m venv venv
.\venv\Scripts\activate
</pre>

<h3>2️ Install Dependencies</h3>

<pre>
pip install -r requirements.txt
</pre>

<hr>

<h2> Environment Variables</h2>

Create a <code>.env</code> file:

<pre>
GOOGLE_API_KEY=your_gemini_api_key_here
</pre>

Get API key from:
https://aistudio.google.com/app/apikey

<hr>

<h2> Dependencies</h2>

<pre>
langchain
langchain-core
langchain-community
langgraph
langchain-google-genai
google-generativeai
ddgs
pydantic
python-dotenv
</pre>

Install manually if needed:

<pre>
pip install langchain langchain-core langchain-community langgraph \
langchain-google-genai google-generativeai ddgs pydantic python-dotenv
</pre>

<hr>

<h2> Running the Project</h2>

<pre>
python main.py
</pre>

Example query inside <code>main.py</code>:

<pre>
Impact of American attack on Venezuela
</pre>

<hr>

<h2> Example Output</h2>

<pre>{
  "question": "Impact of American attack on Venezuela",
  "response": "A U.S. military attack on Venezuela would have significant geopolitical...",
  "sources": [
    "BBC News",
    "Reuters",
    "Council on Foreign Relations"
  ],
  "tools_used": ["web_search"],
  "timestamp": "2026-02-07T14:32:11.201Z"
}</pre>

<hr>

<h2> Core Technologies</h2>

<ul>
  <li><b>LangChain 1.x</b> — Agent orchestration</li>
  <li><b>LangGraph</b> — Tool execution runtime</li>
  <li><b>Gemini</b> — LLM reasoning & synthesis</li>
  <li><b>DuckDuckGo</b> — Web search grounding</li>
  <li><b>Pydantic</b> — Structured validation</li>
</ul>

<hr>

<h2> Extending the Agent</h2>

Planned / possible upgrades:

<ul>
  <li> Wikipedia research tool</li>
  <li> Arxiv academic papers</li>
  <li> Citation URL extraction</li>
  <li> PDF research report export</li>
  <li> Multi-agent research planner</li>
  <li> Tavily / Serper web search</li>
</ul>

<hr>

<h2> Compatibility Notes</h2>

<ul>
  <li>Recommended Python: <b>3.10 – 3.12</b></li>
  <li>Python 3.13 may require tool wrappers</li>
  <li>Gemini 2.x models require enabled API access</li>
</ul>

<hr>

<h2> License</h2>

<p>
This project is for educational and research purposes.
</p>

<!-- <hr> -->

<h2 align="center"> Built with LangChain + Gemini</h2>

---

## 👤 Author

**Shreyas J U**  
_Building the future of agentic interfaces._

[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Shreyas-J-U)
[![Portfolio](https://img.shields.io/badge/Portfolio-2563eb?style=for-the-badge&logo=react&logoColor=white)](https://shreyas-portfolio-ten.vercel.app/)

---
