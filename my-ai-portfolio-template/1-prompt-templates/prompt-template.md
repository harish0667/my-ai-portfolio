# Prompt 01: CSV Data Validation

**Task:** Validate a Git commit history CSV file.

## Weak prompt (before)

```text
Check my CSV file and tell me if it is correct.
```

## Improved prompt (after)

```text
ROLE: You are a Python data analyst.

TASK: Validate a Git commit history CSV file for a Release Notes Generator.

CONTEXT: The application uses commits.csv to generate release notes.

INSTRUCTIONS / CONSTRAINTS:
1. Use Python and Pandas.
2. Check for the required columns:
   commit_hash, author, date, message,
   files_changed, release_tag.
3. Check whether the CSV file is empty.
4. Identify missing values.
5. Check whether files_changed contains valid numbers.
6. Display clear error messages for invalid data.
7. Do not modify valid commit records.

FORMAT / AUDIENCE / TONE:
Provide Python code with simple explanations
for a beginner Python developer.
```

## Scores (1 to 5)

Record your actual scores after testing.

| Tool | Version | Relevance | Format | Tone | Accuracy |
|---|---|---|---|---|---|
| ChatGPT | Before | | | | |
| ChatGPT | After | | | | |
| Gemini | Before | | | | |
| Gemini | After | | | | |
| Claude | Before | | | | |
| Claude | After | | | | |
| Copilot | Before | | | | |
 
## Failure observed

- CSV files may contain missing values.
- Required columns may be missing.
- Invalid data can cause application errors.

## Change made

- Added required column validation.
- Added missing-value checks.
- Added empty-file validation.
- Improved error handling.

## Result after change

Record the actual result after testing the improved prompt.

## Honest conclusion

The improved prompt provides more specific instructions for validating commit data and helps produce more structured Python code.
