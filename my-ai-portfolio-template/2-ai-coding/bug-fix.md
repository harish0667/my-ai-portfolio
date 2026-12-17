# AI Coding – Bug Identification and Fix

## Project
Release Notes Generator from Commits

## Bug Identified
The CSV processing program may fail when the uploaded CSV file does not contain all the required columns.

## Problem
The application expects the following columns:

- commit_hash
- author
- date
- message
- files_changed
- release_tag

If a required column is missing, the program may produce an error during data processing.

## Expected Behaviour
The application should identify missing columns and display a clear error message instead of continuing with invalid data.

## AI Assistance
Generative AI was used to understand the issue and suggest a solution using Python and Pandas.

## Solution Implemented
1. Added validation for required CSV columns.
2. Checked whether the CSV file is empty.
3. Added missing-value checks.
4. Added error handling for missing files and invalid CSV data.
5. Displayed clear messages for validation problems.

## Testing
Test the program with:
- A valid CSV file.
- A CSV file with missing columns.
- An empty CSV file.
- A CSV file with invalid files_changed values.

Record the actual test results before submission.

## Result
The validation code identifies missing required columns and displays an appropriate error message.

## Learning Outcome
Learned how AI can help with Python debugging, error handling and improving code reliability.
