# Interactive Code Analyst Agent

## LLM-Based Code Analysis and Understanding System

## Overview

Interactive Code Analyst Agent is an LLM-based project focused on understanding, analyzing, and interactively explaining source code.

The main objective is to build a system that can understand code reliably, explain its structure and behavior, and communicate potential problems or analysis limitations transparently.

The project treats documentation and explanation as capabilities derived from a broader code analysis and understanding system.

## Main Objectives

- Understand source code structure and behavior.
- Explain classes, functions, dependencies, and execution flow.
- Answer questions about analyzed code.
- Identify suspicious behavior and communicate uncertainty.
- Provide a foundation for future code analysis capabilities.

## Initial Scope

The first prototype focuses on:

- Interactive code analysis.
- Code structure understanding.
- Code explanation.
- Question answering about source code.
- Basic awareness of potential problems and analysis limitations.

Advanced bug detection, security analysis, and automated code repair are planned as possible future extensions and are not part of the initial implementation.

## Technology

| Component               | Technology       |
| ----------------------- | ---------------- |
| Programming Language    | Python (planned) |
| LLM Runtime             | Ollama           |
| Initial Model           | Qwen2.5-Coder 7B |
| Version Control         | Git and GitHub   |
| Development Environment | To be finalized  |

## Development Status

\<details> \<summary>Initial feasibility experiments\</summary>

Two preliminary experiments have been conducted using Qwen2.5-Coder 7B:

1. General code understanding and explanation.
2. Error identification, execution tracing, and issue classification.

The experiments demonstrated basic code comprehension capabilities but also revealed limitations in execution tracing, state tracking, and reliable issue classification.

The results indicate that raw LLM output should not be treated as verified analysis without appropriate checks.

\</details>

**Current phase:** Initial design and feasibility validation completed. Prototype implementation is the next step.

## Project Structure

```text
Interactive-Code-Analyst-Agent/
│
├── README.md
├── DECISIONS.md
├── DEVELOPMENT_LOG.md
├── ARCHITECTURE.md
│
└── (Implementation files will be added later)
```

## Core Design Principle

**Reliable code understanding comes before explanation.**

The system should not hide syntax errors, logical problems, ambiguities, or limitations simply to produce a fluent explanation.

When reliable analysis is not possible, uncertainty should be explicitly communicated.

## Future Development

Potential future extensions include:

- Advanced bug detection.
- Security vulnerability analysis.
- Automated code repair.
- More reliable code verification techniques.

These capabilities will build upon the shared code analysis core.

## License

To be determined.
