# Prompt 04: Technical Changelog Generation

**Task:** Generate a technical changelog from Git commits.

## Weak prompt (before)

```text
Create a technical changelog from my Git history.
```

## Improved prompt (after)

```text
ROLE: You are a senior software developer.

TASK: Generate a technical changelog from Git commits.

CONTEXT: The changelog is intended for developers
and software maintenance teams.

INSTRUCTIONS / CONSTRAINTS:
1. Organize commits by category.
2. Include Feature, Fix, Improvement, Docs and Chore.
3. Preserve the original commit hashes.
4. Explain the technical changes clearly.
5. Do not invent technical details.
6. Every changelog entry must map to at least
   one supplied commit hash.
7. Use only the selected release commits.

FORMAT / AUDIENCE / TONE:
Use Markdown headings and bullet points.
Write in a concise technical style.
Make the output easy for developers to read.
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

- Commit hashes may be removed.
- Technical details may be oversimplified.
- Changes may be grouped incorrectly.

## Change made

- Required original commit hashes.
- Added category-based organization.
- Specified a technical writing style.
- Restricted generation to selected release commits.

## Result after change

Record whether the changelog preserves hashes and correctly represents the supplied commits.

## Honest conclusion

The improved prompt produces a more structured technical changelog that is useful for developers.
