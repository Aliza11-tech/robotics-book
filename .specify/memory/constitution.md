<!-- SYNC IMPACT REPORT
Version change: 1.0.0 → 1.1.0
Modified principles:
- Technical Accuracy → Technical Accuracy from Authoritative Sources
- Clarity Focus → Clarity for Advanced Students
- Reproducibility → Reproducibility of Code and Claims
- Development Approach → Spec-driven Modular Development

Added sections: Sources & Citations, Writing & Structure, Technical Constraints, Quality & Validation
Removed sections: None
Templates requiring updates:
- .specify/templates/plan-template.md ✅ updated to align with new principles
- .specify/templates/spec-template.md ✅ updated to align with new principles
- .specify/templates/tasks-template.md ✅ updated to align with new principles
- .specify/templates/commands/*.md ⚠ pending (no command files found)
Follow-up TODOs: None
-->

# AI/Spec-Driven Book on Physical AI & Humanoid Robotics with RAG Chatbot Constitution

## Core Principles

### Technical Accuracy from Authoritative Sources
All factual and technical claims must be source-backed with official documentation from authoritative sources like ROS 2, Gazebo, NVIDIA Isaac, OpenAI, FastAPI, Qdrant, and peer-reviewed research. No hallucinated APIs or features are allowed - all technical content must be verifiable from official sources.

### Clarity for Advanced Students
Content must be clear and accessible to senior undergraduate and early graduate level students studying AI and robotics. Technical concepts should be explained with appropriate depth and context for this target audience level.

### Reproducibility of Code and Claims
All code examples must be executable and minimal, with complete reproducibility of all specifications and technical claims. Every implementation detail must be documented to ensure others can reproduce results and implementations exactly.

### Spec-driven Modular Development
Development follows a documentation-first workflow using Spec-Kit Plus with modular, spec-driven development practices. Each feature must have clear specifications before implementation, following the flow: sp.constitution → sp.specify → sp.plan → sp.task.

### Consistent Terminology Across Book, Specs, and Chatbot
All terminology must be consistent across the book content, specifications, and RAG chatbot implementation. This ensures users experience unified language and concepts whether reading the book or interacting with the chatbot.

### RAG-First Architecture
The RAG chatbot must answer strictly from book content when required, supporting user-selected text queries with responses traceable to specific book sections. The stack uses OpenAI Agents/ChatKit, FastAPI, Neon Postgres, and Qdrant Cloud for reliable content retrieval.

## Technical Constraints

### Deployment and Version Control Standards
Deployment occurs via Docusaurus on GitHub Pages with GitHub required for version control. The RAG chatbot must support user-selected text queries and answer strictly from book content with traceability to specific sections.

### Robotics Stack Requirements
The robotics stack must utilize ROS 2, Gazebo/Unity, NVIDIA Isaac Sim & Isaac ROS. Code examples must be syntactically correct and executable, with no placeholders in final output.

## Development Workflow

### Documentation and Validation Requirements
Each module must include Objectives, Architecture overview, Key concepts, Implementation walkthrough, and Validation/testing notes. All factual and technical claims must be source-backed with official documentation and peer-reviewed research, using Markdown references with links.

### Quality and Validation Standards
No placeholders are allowed in final output, all code must be syntactically correct, and RAG answers must be traceable to book sections. The Docusaurus (MDX-compatible) formatting ensures consistent presentation across the book.

## Governance

### Constitution Compliance and Amendments
This constitution supersedes all other development practices and must be followed in all project activities. All pull requests and reviews must verify compliance with these principles. Any amendments to this constitution require explicit documentation, approval, and migration planning.

**Version**: 1.1.0 | **Ratified**: 2025-06-13 | **Last Amended**: 2025-12-23