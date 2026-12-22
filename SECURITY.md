# Security

**Read a skill before installing it.** A skill is a set of instructions your agent follows with your permissions. That applies to these too.

What is here: Markdown instructions, two installers that only copy local folders, and development scripts. The skills themselves ship no executable code. `evals/run.py` calls a model and runs only when you run it.

## Reporting
Use **Security > Report a vulnerability** on the GitHub repository (private reporting). Do not open a public issue for a vulnerability. Examples: a skill that leads an agent to delete without approval, leak data or weaken protections; an installer that writes outside its target.
