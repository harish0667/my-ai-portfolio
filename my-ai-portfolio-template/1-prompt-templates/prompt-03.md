# Prompt 03: Release Notes Generation

**Task:** Generate user-friendly software release notes.

## Weak prompt (before)

```text
Generate release notes from these commits.
```

## Improved prompt (after)

```text
ROLE: You are a professional software documentation writer.

TASK: Generate user-friendly release notes from Git commits.

CONTEXT: The application converts commit history into
release notes for software users.

INSTRUCTIONS / CONSTRAINTS:
1. Use only the supplied commit information.
2. Include features and fixes.
3. Explain technical changes in simple language.
4. Avoid programming jargon.
5. Do not invent features or claim changes that
   are not supported by the commits.
6. Include at least one real commit hash for
   every release-note item.
7. Return the commit hashes with each item.

FORMAT / AUDIENCE / TONE:
Use headings and bullet points.
Write for ordinary software users.
Keep the language simple and professional.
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

- Release notes may contain technical jargon.
- AI may generate unsupported features.
- Important fixes may be missed.
- Commit hashes may not be included.

## Change made

- Added user-friendly language instructions.
- Restricted output to supplied commits.
- Required commit hashes for traceability.
- Focused on features and fixes.

## Result after change

Record whether the generated notes are easier to understand and correctly linked to commits.

## Honest conclusion

The improved prompt helps generate readable release notes while maintaining traceability to the original Git commits.
