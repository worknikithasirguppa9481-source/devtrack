
from issues.models import Reporter, Issue, CriticalIssue, LowPriorityIssue

reporter = Reporter(1, "Nikitha", "nikitha@example.com", "Support")

issue = Issue(
    101,
    "Login not working",
    "User is unable to login",
    "open",
    "high",
    1
)

critical = CriticalIssue(
    102, "Payment failure", "Payment transaction failing", "open", 1
)

low = LowPriorityIssue(
    103, "UI alignment issue", "Button alignment needs correction", "open", 1
)

reporter.validate()
issue.validate()
critical.validate()
low.validate()

print(reporter.to_dict())
print(issue.to_dict())
print(issue.describe())
print(critical.describe())
print(low.describe())
