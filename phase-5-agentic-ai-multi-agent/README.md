# Phase 5 — Agentic AI & Multi-Agent Systems

> ⏱️ **Thời gian:** 6–8 tuần | 📊 **Độ khó:** ⭐⭐⭐⭐ Advanced
>
> 🔥 **Đây là phase CORE — kiến thức differentiate bạn với các ứng viên khác**

---

## 🎯 Mục tiêu Phase này

Sau khi hoàn thành Phase 5, bạn sẽ:
- ✅ Thiết kế & build agentic AI systems (ReAct, Plan-and-Execute)
- ✅ Xây dựng multi-agent workflows với LangGraph
- ✅ Tool use: database query, API calling, code execution
- ✅ Handle edge cases: loops, errors, timeouts, guardrails

---

## 📘 Tuần 1–2: Agent Fundamentals

### Agent là gì?
```
Agent = LLM + Tools + Memory + Planning

┌──────────────────────────────────────────────────────┐
│                    AGENT LOOP                         │
│                                                       │
│   ┌─────────┐    ┌──────────┐    ┌─────────────┐    │
│   │  Input   │───▶│   LLM    │───▶│  Decision   │    │
│   │ (query)  │    │ (think)  │    │ Tool / Reply│    │
│   └─────────┘    └──────────┘    └──────┬──────┘    │
│                       ▲                  │            │
│                       │           ┌──────▼──────┐    │
│                       │           │  Execute    │    │
│                       │           │  Tool       │    │
│                       │           └──────┬──────┘    │
│                       │                  │            │
│                       └──────────────────┘            │
│                     (tool result → next iteration)    │
│                                                       │
│   Loop continues until: Final Answer / Max steps     │
└──────────────────────────────────────────────────────┘
```

### Build Agent từ đầu (không framework)
```python
from openai import OpenAI
import json
from typing import Callable

class SimpleAgent:
    """Minimal agent implementation — understand the core before using frameworks."""
    
    def __init__(self, model: str = "gpt-4o"):
        self.client = OpenAI()
        self.model = model
        self.tools: dict[str, Callable] = {}
        self.tool_schemas: list[dict] = []
        self.max_steps = 10
        self.conversation: list[dict] = []
    
    def register_tool(self, name: str, func: Callable, description: str, parameters: dict):
        """Register a tool the agent can use."""
        self.tools[name] = func
        self.tool_schemas.append({
            "type": "function",
            "function": {
                "name": name,
                "description": description,
                "parameters": parameters,
            },
        })
    
    def run(self, query: str, system_prompt: str = None) -> str:
        """Run agent loop until final answer or max steps."""
        self.conversation = [
            {"role": "system", "content": system_prompt or "You are a helpful AI assistant."},
            {"role": "user", "content": query},
        ]
        
        for step in range(self.max_steps):
            print(f"\n--- Step {step + 1} ---")
            
            # Call LLM
            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.conversation,
                tools=self.tool_schemas if self.tool_schemas else None,
                tool_choice="auto",
            )
            
            message = response.choices[0].message
            
            # If no tool calls → final answer
            if not message.tool_calls:
                print(f"✅ Final Answer")
                return message.content
            
            # Execute tool calls
            self.conversation.append(message)
            
            for tool_call in message.tool_calls:
                func_name = tool_call.function.name
                func_args = json.loads(tool_call.function.arguments)
                
                print(f"🔧 Calling: {func_name}({func_args})")
                
                try:
                    result = self.tools[func_name](**func_args)
                    result_str = json.dumps(result, default=str)
                except Exception as e:
                    result_str = json.dumps({"error": str(e)})
                
                print(f"📋 Result: {result_str[:200]}")
                
                self.conversation.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result_str,
                })
        
        return "Max steps reached without final answer."


# === EXAMPLE: SQL Agent ===
import sqlite3

# Setup database
conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE employees (id INT, name TEXT, department TEXT, salary REAL)")
conn.execute("INSERT INTO employees VALUES (1, 'Alice', 'Engineering', 120000)")
conn.execute("INSERT INTO employees VALUES (2, 'Bob', 'Marketing', 85000)")
conn.execute("INSERT INTO employees VALUES (3, 'Charlie', 'Engineering', 130000)")
conn.commit()

def execute_sql(query: str) -> dict:
    """Execute SQL query and return results."""
    cursor = conn.execute(query)
    columns = [desc[0] for desc in cursor.description] if cursor.description else []
    rows = cursor.fetchall()
    return {"columns": columns, "rows": rows, "row_count": len(rows)}

def get_schema() -> dict:
    """Get database schema."""
    cursor = conn.execute("SELECT sql FROM sqlite_master WHERE type='table'")
    schemas = [row[0] for row in cursor.fetchall()]
    return {"tables": schemas}

# Create agent
agent = SimpleAgent(model="gpt-4o-mini")

agent.register_tool(
    name="execute_sql",
    func=execute_sql,
    description="Execute a SQL query on the database. Use SELECT only.",
    parameters={
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "SQL SELECT query to execute"},
        },
        "required": ["query"],
    },
)

agent.register_tool(
    name="get_schema",
    func=get_schema,
    description="Get the database schema to understand available tables and columns.",
    parameters={"type": "object", "properties": {}},
)

# Run
result = agent.run(
    "What is the average salary in the Engineering department?",
    system_prompt="""You are a data analyst. Use the tools to query the database.
    Always check the schema first before writing queries.
    Only use SELECT queries - never modify data.""",
)
print(f"\n🎯 Answer: {result}")
```

### LangGraph (⭐ Production Framework)
```python
# pip install langgraph langchain-openai langchain-core
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from typing import TypedDict, Annotated, Sequence
import operator

# === STATE ===
class AgentState(TypedDict):
    messages: Annotated[Sequence, operator.add]
    next_action: str

# === NODES ===
llm = ChatOpenAI(model="gpt-4o-mini")

def researcher(state: AgentState) -> AgentState:
    """Research node — gathers information."""
    messages = state["messages"]
    response = llm.invoke([
        SystemMessage(content="You are a researcher. Gather key facts about the topic."),
        *messages,
    ])
    return {"messages": [response], "next_action": "analyze"}

def analyzer(state: AgentState) -> AgentState:
    """Analysis node — analyzes gathered information."""
    messages = state["messages"]
    response = llm.invoke([
        SystemMessage(content="You are an analyst. Analyze the research and provide insights."),
        *messages,
    ])
    return {"messages": [response], "next_action": "summarize"}

def summarizer(state: AgentState) -> AgentState:
    """Summary node — creates final summary."""
    messages = state["messages"]
    response = llm.invoke([
        SystemMessage(content="Create a concise executive summary with key findings and recommendations."),
        *messages,
    ])
    return {"messages": [response], "next_action": "end"}

# === ROUTING ===
def route(state: AgentState) -> str:
    if state["next_action"] == "analyze":
        return "analyzer"
    elif state["next_action"] == "summarize":
        return "summarizer"
    return END

# === BUILD GRAPH ===
workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("researcher", researcher)
workflow.add_node("analyzer", analyzer)
workflow.add_node("summarizer", summarizer)

# Add edges
workflow.set_entry_point("researcher")
workflow.add_conditional_edges("researcher", route)
workflow.add_conditional_edges("analyzer", route)
workflow.add_edge("summarizer", END)

# Compile
app = workflow.compile()

# Run
result = app.invoke({
    "messages": [HumanMessage(content="Analyze the impact of AI on healthcare")],
    "next_action": "research",
})

for msg in result["messages"]:
    print(f"\n{'='*50}\n{msg.content[:500]}")
```

---

## 📘 Tuần 3–4: Multi-Agent Systems

### Supervisor Pattern (phổ biến nhất)
```python
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from typing import TypedDict, Annotated, Literal
import operator
import json

class MultiAgentState(TypedDict):
    messages: Annotated[list, operator.add]
    next_agent: str
    final_answer: str

llm = ChatOpenAI(model="gpt-4o")

# === SUPERVISOR ===
def supervisor(state: MultiAgentState) -> MultiAgentState:
    """Supervisor decides which agent to call next."""
    response = llm.invoke([
        SystemMessage(content="""
You are a supervisor managing a team of agents:
- sql_agent: Queries databases, analyzes data
- search_agent: Searches documents and knowledge bases
- report_agent: Creates formatted reports and summaries

Based on the conversation, decide which agent should act next.
If all work is done, set next_agent to "FINISH".

Respond with JSON: {"next_agent": "<agent_name>", "instruction": "<what to do>"}
"""),
        *state["messages"],
    ])
    
    decision = json.loads(response.content)
    return {
        "messages": [response],
        "next_agent": decision["next_agent"],
        "final_answer": "",
    }

# === WORKER AGENTS ===
def sql_agent(state: MultiAgentState) -> MultiAgentState:
    """SQL expert agent."""
    response = llm.invoke([
        SystemMessage(content="""
You are a SQL expert. When given a question about data:
1. Write the appropriate SQL query
2. Explain what the query does
3. Provide the results

Available tables: employees(id, name, department, salary, hire_date)
"""),
        *state["messages"],
    ])
    return {"messages": [response], "next_agent": "", "final_answer": ""}

def search_agent(state: MultiAgentState) -> MultiAgentState:
    """Knowledge search agent."""
    response = llm.invoke([
        SystemMessage(content="""
You are a knowledge search expert. Search through documents and provide relevant information.
Always cite your sources.
"""),
        *state["messages"],
    ])
    return {"messages": [response], "next_agent": "", "final_answer": ""}

def report_agent(state: MultiAgentState) -> MultiAgentState:
    """Report generation agent."""
    response = llm.invoke([
        SystemMessage(content="""
You are a report writer. Create a well-formatted, professional report based on the 
information gathered by other agents. Include:
- Executive Summary
- Key Findings
- Data Analysis
- Recommendations
"""),
        *state["messages"],
    ])
    return {"messages": [response], "next_agent": "", "final_answer": response.content}

# === ROUTING ===
def route_supervisor(state: MultiAgentState) -> str:
    next_agent = state.get("next_agent", "")
    if next_agent == "FINISH" or next_agent == "":
        return END
    return next_agent

# === BUILD GRAPH ===
workflow = StateGraph(MultiAgentState)

workflow.add_node("supervisor", supervisor)
workflow.add_node("sql_agent", sql_agent)
workflow.add_node("search_agent", search_agent)
workflow.add_node("report_agent", report_agent)

workflow.set_entry_point("supervisor")
workflow.add_conditional_edges("supervisor", route_supervisor, {
    "sql_agent": "sql_agent",
    "search_agent": "search_agent",
    "report_agent": "report_agent",
    END: END,
})

# After each worker, go back to supervisor
workflow.add_edge("sql_agent", "supervisor")
workflow.add_edge("search_agent", "supervisor")
workflow.add_edge("report_agent", "supervisor")

app = workflow.compile()
```

### Error Handling & Guardrails
```python
import asyncio
from typing import Optional

class AgentGuardrails:
    """Safety guardrails for AI agents."""
    
    def __init__(
        self,
        max_steps: int = 15,
        max_tokens_budget: int = 50000,
        timeout_seconds: int = 120,
    ):
        self.max_steps = max_steps
        self.max_tokens_budget = max_tokens_budget
        self.timeout_seconds = timeout_seconds
        self.current_step = 0
        self.tokens_used = 0
    
    def check_step_limit(self) -> bool:
        self.current_step += 1
        if self.current_step > self.max_steps:
            raise AgentError(f"Max steps ({self.max_steps}) exceeded — possible infinite loop")
        return True
    
    def check_token_budget(self, tokens: int) -> bool:
        self.tokens_used += tokens
        if self.tokens_used > self.max_tokens_budget:
            raise AgentError(f"Token budget ({self.max_tokens_budget}) exceeded")
        return True
    
    def validate_tool_call(self, tool_name: str, args: dict) -> bool:
        """Validate tool calls before execution."""
        # Block dangerous SQL
        if tool_name == "execute_sql":
            query = args.get("query", "").upper()
            dangerous = ["DROP", "DELETE", "UPDATE", "INSERT", "ALTER", "TRUNCATE"]
            if any(keyword in query for keyword in dangerous):
                raise AgentError(f"Dangerous SQL blocked: {query[:100]}")
        
        # Block unrestricted API calls
        if tool_name == "http_request":
            url = args.get("url", "")
            if not url.startswith(("https://api.internal.", "https://api.company.")):
                raise AgentError(f"External API call blocked: {url}")
        
        return True
    
    async def run_with_timeout(self, coro):
        """Run async operation with timeout."""
        try:
            return await asyncio.wait_for(coro, timeout=self.timeout_seconds)
        except asyncio.TimeoutError:
            raise AgentError(f"Operation timed out after {self.timeout_seconds}s")

class AgentError(Exception):
    """Custom exception for agent errors."""
    pass
```

### Human-in-the-Loop
```python
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import StateGraph

# Add checkpointing for human-in-the-loop
memory = MemorySaver()
app = workflow.compile(checkpointer=memory, interrupt_before=["report_agent"])

# Run until interrupt
config = {"configurable": {"thread_id": "conversation-1"}}
result = app.invoke(
    {"messages": [HumanMessage(content="Generate quarterly report")]},
    config=config,
)

# At this point, execution pauses before report_agent
# Human reviews the intermediate results...
print("Intermediate results for review:")
for msg in result["messages"]:
    print(msg.content[:200])

# Human approves → continue
# (In production this would be via API/UI)
final_result = app.invoke(None, config=config)  # Resume
```

---

## 📘 Tuần 5–6: Enterprise Use Cases

### Use Case 1: Business Intelligence Agent
```python
"""
Architecture:

User Query: "Show me revenue trends for Q1-Q4"
    │
    ▼
┌──────────────┐
│   Router     │── Classify intent (data query / report / explanation)
└──────┬───────┘
       │
       ├──▶ ┌──────────────┐
       │    │  SQL Builder  │── Generate SQL from natural language
       │    └──────┬───────┘
       │           │
       │    ┌──────▼───────┐
       │    │  SQL Runner   │── Execute query safely
       │    └──────┬───────┘
       │           │
       │    ┌──────▼───────┐
       │    │  Analyzer    │── Interpret results, find insights
       │    └──────┬───────┘
       │           │
       └──▶ ┌──────▼───────┐
            │  Presenter   │── Format response (text + charts)
            └──────────────┘
"""
```

### Use Case 2: Customer Service Multi-Agent
```python
"""
Architecture:

Customer: "I want to return my order"
    │
    ▼
┌──────────────┐
│   Greeter    │── Welcome, identify customer
└──────┬───────┘
       │
┌──────▼───────┐
│   Classifier │── billing | tech_support | returns | general
└──────┬───────┘
       │ (returns)
┌──────▼───────┐
│  Returns     │── Check policy, validate order, process return
│  Specialist  │
└──────┬───────┘
       │ (if complex)
┌──────▼───────┐
│  Escalation  │── Create ticket, notify human agent
└──────────────┘
"""
```

---

## 📝 Bài tập Phase 5

1. **Simple ReAct Agent** – Agent + Calculator + Web Search, build from scratch
2. **SQL Agent** – Natural language → SQL → Results → Explanation
3. **Multi-Agent Research System** – Researcher + Analyst + Writer using LangGraph
4. **BI Assistant** – Query data + Generate charts + Explain insights
5. **Customer Service Bot** – Router + Domain specialists + Escalation

---

## 🏁 Checklist hoàn thành Phase 5

- [ ] Build agent from scratch (no framework) — hiểu core loop
- [ ] LangGraph: StateGraph, nodes, edges, conditional routing
- [ ] Multi-agent: Supervisor pattern, worker agents
- [ ] **Tool calling: SQL, API, code execution** ⭐
- [ ] Error handling: max steps, timeout, circuit breakers
- [ ] **Guardrails: input validation, SQL injection prevention** ⭐
- [ ] Human-in-the-loop (checkpoint + interrupt)
- [ ] Memory: conversation buffer + long-term storage
- [ ] Build 1 multi-agent system với 3+ agents
- [ ] Deploy 1 agentic system locally

---

## ➡️ Tiếp theo: [Phase 6 — DevOps / MLOps](../phase-6-devops-mlops/README.md)
