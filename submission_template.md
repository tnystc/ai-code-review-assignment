# AI Code Review Assignment (Python)

## Candidate
- Name: Tanay Sütcü
- Approximate time spent: 1.5 hour

---

# Task 1 — Average Order Value

## 1) Code Review Findings
### Critical bugs
- Zero division bug: If there is no valid orders or the input list is empty, the function will raise a ZeroDivisionError.
- Incorrect denominator: In the original code, count variable includes non-cancelled orders which produces incorrect average.

### Edge cases & risks
- Assumes every order contains "status" and "amount" keys and there is not any other key.
- Assumes "amount" values are numeric.
- Assumes keys are written case-sensitive.
- Does not handle missing or malformed order entries.

### Code quality / design issues
- No validation or defensive programming for unexpected inputs.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only non-cancelled orders.
- Guard against division by zero.

### Corrected code
See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

 ### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

#### Test cases:
- Empty list
- All orders cancelled
- All orders non-cancelled
- Mixed
- Large numeric amounts


## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation
- Does not mention assumptions about input structure.
- Needs clarification or correction about dividing number of "non-cancelled" orders.

### Rewritten explanation
- This function computes average order value by summing the amounts of all non-cancelled orders and dividing by the number of non-cancelled orders. It correctly excludes cancelled orders from the calculation. Function returns zero if there is no non-cancelled orders and avoids division by zero.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The core logic is flawed, and there is division by zero risk.
- Confidence & unknowns: High confidence after fix. Behaviour is correct under the assumption of a consistent structure.

---

# Task 2 — Count Valid Emails

## 1) Code Review Findings
### Critical bugs
- Counts any string containing "@" as valid, which skips almost every edge case. Original implementation is fundementally wrong.
- Does not verify input type. Input should be string.

### Edge cases & risks
- Accepts invalid email formats. (Detail of edge cases will be in the Proposed Fixes section)

### Code quality / design issues
- It needs clarification about the scope of the validation, since email addresses follow a big set of rules.
- Email verification on an industrial standart requires heavy pipelines. Covering everything in a single function is illogical.
- Lacks defensive programming.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Ensure type safety (strings).
- Use regular expression.
- Additional if statements to cover parts which regex skipped.

#### Cases covered after the fix:
- Allows only one @
- Rejects empty local or domain part.
- Rejects double dots or starting/ending with dot.
- Local part allows: a-zA-Z0-9._%+-
- Domain part allows: a-zA-Z0-9.-
- TLD allows: a-zA-Z
- TLD length >= 2
- Rejects hyphen at start/end of any label.

#### Cases not covered after the fix:
- Double quotes extend the character and combination limitations: e.g. "John..Doe"@example.com is valid but rejected in current code. 
- International characters are also rejected.

### Corrected code
See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`. 


### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

#### Test cases:
- Empty list
- Valid emails
- Random empty strings
- Non-string inputs
- Edge cases that are mentions in the proposed fixes.
- International characters or quoted emails. (Expected rejection)

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation
- Does not define a "valid" email.
- Overstates the correctness and safety.
- Does not mention edge cases that are not covered.

### Rewritten explanation
- This function counts email addresses that match a defined validation rule set using a regular expression. It ensures type safety, enforces correct structure (single @, valid characters, valid domain and TLD), and rejects malformed addresses. Some valid but uncommon formats (e.g. quoted or internationalized emails) are intentionally excluded.

## 4) Final Judgment
- Decision: Reject
- Justification: The original implementation does not meaningfully validate email addresses. It is too shallow implementation to be considered as a base, so my decision is reject.
- Confidence & unknowns: High confidence if the scope is defined. For unknown scope, function behaves conservative.
---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings
### Critical bugs
- Zero division bug: If all values are None or invalid, the function will raise a ZeroDivisionError.
- Incorrect denominator: Divides by the total number of inputs instead of the number of valid measurements.
- Unsafe casting: float(v) may raise ValueError or TypeError.

### Edge cases & risks
- All values invalid or None (zero division)
- Mixed types (strings, invalid numerics)

### Code quality / design issues
- No error handling for invalid numeric values.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only valid numeric measurements.
- Safely handle ValueError and TypeError during casting.
- Guard against division by zero.

### Corrected code
See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

#### Test cases:
- Empty list
- All None values
- Mixed valid and invalid numeric strings
- Large numeric values

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation
- Claims accurate averaging while using an incorrect denominator.
- States mixed input types are safely handled, which is false.

### Rewritten explanation
- This function computes the average of valid numeric measurements by ignoring (None) values and entries that cannot be safely converted to floats. Only successfully parsed values contribute to both the total and the count. If no valid measurements exist, the function safely returns 0.

## 4) Final Judgment
- Decision: Request Changes
- Justification: Incorrect averaging logic and unsafe type casting.
- Confidence & unknowns: High confidence after the fix.
