# DAG Community

Public repo - 

https://github.com/AI-Solutions-KK/dag-community.git

> **Note**  
> This repository is the **community-facing workspace** for DAG — a domain-agnostic GenAI framework.  
> The **core orchestration engine is maintained privately** and released via PyPI.  
> This repo focuses on **interfaces, plugins, examples, and documentation** for community collaboration.

---
# DAG

> ### Status  
> This project is under active development and is planned for public release on **PyPI (Python Package Index)** soon.  
> The repository is open to the community for review, discussion, and early collaboration.


## System Architecture  

![System_Design](system_architecture.png)

---
## System Design 
---
![System_Design](system_design.png)




**DAG** is a **Domain-Agnostic GenAI framework** designed to help teams build production-ready AI systems with minimal code, controlled cost, and maximum flexibility.

DAG is not an application.  
It is a **reusable backend foundation** on top of which multiple GenAI-powered systems can be built.

---

## Why DAG?

Most GenAI implementations today suffer from one or more of the following:

- Tight coupling to a specific LLM, embedding model, or library
- Manual and error-prone document ingestion pipelines
- Uncontrolled LLM usage and high operational cost
- Architectures that work for one project but cannot be reused
- Difficult transition from prototype to production

DAG exists to solve these problems by providing a **clean, extensible, and reusable framework**.

---

## What DAG Is

- A **framework**, not a chatbot
- A **backend system**, not a UI
- A **foundation layer**, not a one-off solution
- A **production-oriented design**, not a demo stack

---

## Core Philosophy

### Domain-Agnostic by Design
DAG does not assume anything about your domain.

The same framework can power:
- finance assistants
- HR and IT systems
- internal knowledge bases
- policy and compliance tools
- customer support backends
- multi-agent enterprise workflows

Only configuration and custom logic change — the core remains the same.

---

### Configuration Over Hardcoding
System behavior is driven by configuration rather than framework modification.

Through configuration, users can control:
- model selection
- cost policies
- enabled capabilities
- tool availability

This allows systems to evolve without rewriting core logic.

---

### Cost Awareness Is Built-In
Cost control is a **first-class concern** in DAG.

The framework allows:
- disabling LLM usage entirely
- running retrieval-only systems
- selectively enabling expensive operations
- preventing accidental cost escalation

This makes DAG suitable for enterprise and regulated environments.

---

### Document-First Systems
DAG is built for real organizations where knowledge already exists as documents.

- Documents are treated as primary knowledge sources
- Processing happens automatically when the system starts
- Previously processed content is reused
- No manual ingestion scripts are required

Users add documents and run the service.

---

### Plug-and-Play Custom Logic
DAG does not force users into a proprietary agent or tool system.

You can:
- attach your own functions
- integrate existing services
- reuse internal libraries
- connect external APIs

DAG provides orchestration and routing — **you own the logic**.

---

## Typical Usage Pattern

At a high level, teams using DAG typically:

1. Add domain documents
2. Configure models and policies
3. (Optional) Attach custom logic
4. Start the API service
5. Interact with the system via API

No internal framework knowledge is required to get started.

---

## Production-Ready Focus

DAG is designed for long-running backend services and supports:

- session-based interactions
- consistent response formats
- observability hooks
- environment-based configuration
- secret management compatibility

It is intended to be deployed as a real backend system.

---

---

## Scope of This Repository

This repository contains:
- the DAG framework core
- reusable abstractions and runtime
- extensibility points for custom systems

Application-specific implementations live **outside** the framework.

---

---

## How DAG Is Different From Existing GenAI Systems

Most existing GenAI systems fall into one of these categories:

- **Libraries** that require you to design your own architecture
- **Opinionated frameworks** that lock you into specific patterns
- **Agent stacks** that work well for demos but struggle in production
- **Vertical solutions** built for a single domain

DAG takes a fundamentally different approach.

It is **not a replacement** for existing frameworks —  
it is a **host layer** that can run *above*, *below*, or *alongside* them.

---

## DAG as a Host Framework

DAG is designed to **host other GenAI frameworks**, not compete with them.

You can use:
- LangChain
- LangGraph
- Agno
- Custom agent systems
- Plain Python logic

inside DAG **without rewriting your system architecture**.

DAG provides the stable runtime, while other frameworks operate as plugins or internal components.

---

## A Simple Rule

> **If you know DAG, you don’t need to learn other frameworks.**  
> **If you know other frameworks, you don’t need to learn DAG — it still works.**

DAG adapts to the developer, not the other way around.

---

## Why This Matters

Teams often struggle when:
- different projects use different GenAI stacks
- knowledge does not transfer between systems
- migrations become expensive and risky

With DAG:
- one backend foundation supports many approaches
- teams can standardize on a single runtime
- experimentation does not break production systems

---

## Framework-Neutral by Default

DAG does not impose:
- a specific agent abstraction
- a specific chaining mechanism
- a specific prompt structure
- a specific reasoning style

It focuses on:
- orchestration
- lifecycle management
- cost control
- extensibility
- production safety

Everything else is optional.

---

## Build Once, Evolve Forever

With DAG:
- today’s system can use simple retrieval
- tomorrow’s system can use agents
- next year’s system can use a new framework

All without changing the foundation.

---

## The DAG Slogan

> **DAG doesn’t replace your tools.  
> It gives them a place to live.**

---



---

## Documentation

- **README.md** – public, high-level overview (this file)
- **Framework documentation** – detailed internals and lifecycle (separate, forthcoming)
- **Examples** – systems built on top of DAG

---

## License

MIT License



---

## What this repository contains

- **Public interfaces / contracts** (no internal logic)
- **Plugin examples** (retrieval, tools, adapters)
- **Example applications** (e.g., finance assistant)
- **Architecture documentation & diagrams**
- **Contribution roadmap**

This repository **does not** include internal orchestration, cost policies, or proprietary logic.

---

