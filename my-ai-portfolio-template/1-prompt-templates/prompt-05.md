# Prompt 05: Python Debugging and Error Handling

**Task:** Identify and fix bugs in the Release Notes Generator.

## Weak prompt (before)

```text
Find errors in my Python code and fix them.
```

## Improved prompt (after)

```text
ROLE: You are an experienced Python developer.

TASK: Debug a Streamlit-based Release Notes Generator.

CONTEXT: The application uses Python, Pandas,
Streamlit and the Groq API.

INSTRUCTIONS / CONSTRAINTS:
1. Examine the supplied Python code.
2. Identify syntax and runtime errors.
3. Check CSV upload and validation logic.
4. Check release-tag filtering.
5. Check AI response and JSON parsing.
6. Handle Groq API errors.
7. Suggest corrected code.
8. Explain the original bug and its solution.
9. Do not expose API keys or confidential information.
10. Do not change unrelated application functionality.

FORMAT / AUDIENCE / TONE:
Show the original problem, corrected code,
and explanation in separate sections.
Use beginner-friendly explanations.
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

- CSV processing may fail with invalid inputs.
- AI responses may contain invalid JSON.
- API errors may interrupt application execution.
- Missing values may cause unexpected errors.

## Change made

- Added specific debugging instructions.
- Included API error handling requirements.
- Added JSON validation requirements.
- Asked AI to explain the bug and correction.

## Result after change

Record the actual bug-fixing result after testing the suggested code.

## Honest conclusion

The improved prompt gives AI a clearer understanding of the application's technology stack and helps identify and resolve relevant programming errors.
