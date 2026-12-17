# Prompt 02: Commit Classification

**Task:** Classify Git commits into categories.

## Weak prompt (before)

```text
Classify these Git commits.
```

## Improved prompt (after)

```text
ROLE: You are an experienced software developer.

TASK: Classify Git commit messages into five categories.

CONTEXT: This classification is used in an AI-powered
Release Notes Generator.

INSTRUCTIONS / CONSTRAINTS:
1. Classify commits into:
   Feature, Fix, Improvement, Docs and Chore.
2. Return the result in valid JSON format.
3. Include the original commit hash.
4. Do not invent commit information.
5. If a commit message is vague, such as "fix",
   mark it for manual review instead of guessing.
6. Classify only the commits provided.

FORMAT / AUDIENCE / TONE:
Return structured JSON suitable for Python processing.
Use clear and consistent category names.
```

## Scores (1 to 5)

| Tool | Version | Relevance | Format | Tone | Accuracy |
|---|---|---|---|---|---|
| ChatGPT | Before | | | | |
| ChatGPT | After | | | | |
| Gemini | Before | | | | |
| Gemini | After | | | | |
| Claude | Before | | | | |
| Claude | After | | | | |
| Copilot | Before | | | | |
| Copilot | After | | | | |

## Failure observed

- Commit messages may be unclear.
- Similar commits may be classified differently.
- AI may return invalid JSON.
- Commit hashes may be missing from the result.

## Change made

- Clearly defined all five categories.
- Required valid JSON output.
- Required commit hashes in every result.
- Added instructions for vague commit messages.

## Result after change

Record the actual classification accuracy and JSON validity after testing.

## Honest conclusion

The improved prompt provides clearer classification instructions and makes the AI output easier to process using Python.
