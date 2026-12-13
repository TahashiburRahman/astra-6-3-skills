---
name: cli-stream-contract
description: Use when designing a command-line tool that users will automate.
---

# Cli Stream Contract

1. Define stdout for requested data and stderr for logs; no progress decoration in machine output.
2. Document stable exit meanings and when partial results appear, and handle cancellation before finalizing files.
3. Return examples for interactive, piped and failed use with expected streams and exit behavior.
