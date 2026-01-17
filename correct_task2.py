import re

email_regex = re.compile(
    r"^(?!\.)(?!.*\.{2})[a-zA-Z0-9._%+-]+(?<!\.)"
    r"@"
    r"[a-zA-Z0-9.-]+" 
    r"\.[a-zA-Z]{2,}$"                    
)
def count_valid_emails(emails):
    count = 0

    for email in emails:

        if not isinstance(email, str):
            continue

        if not email_regex.match(email):
            continue

        _, domain = email.split("@")

        invalid_hyphen = False
        for label in domain.split("."):
            if not label or label.startswith("-") or label.endswith("-"):
                invalid_hyphen = True
                break

        if invalid_hyphen:
            continue

        count += 1
        

    return count
