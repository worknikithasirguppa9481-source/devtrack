from issues.storage import get_issues_by_status

issues = get_issues_by_status("resolved")

print(issues)