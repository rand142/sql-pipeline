# SQL Pipeline project instructions

- The current workspace has empty placeholders (`main.py.txt`, `config.py.txt`, and `requirements.txt.txt`); no pipeline behavior, database, SQL dialect, or test/build command is established yet. Inspect the repository before making assumptions.
- Before implementing database-specific behavior, clarify the source and target systems, SQL dialect, and required transaction or failure-handling behavior if they are not specified.
- Do not assume the `.txt` placeholders are Python modules or dependency manifests. Confirm the intended file layout before replacing or renaming them.
- Avoid adding dependencies until the implementation requires them; keep dependency declarations consistent with the project’s confirmed manifest.
- When implementation and tests exist, follow their established patterns and run the narrowest relevant tests after changes. Do not claim tests were run when no applicable tests are present.
- Keep credentials and other secrets out of source, logs, and committed configuration; use an explicitly agreed secure configuration mechanism.
