from abc import ABC, abstractmethod


class BaseEntity(ABC):

    @abstractmethod
    def validate(self):
        pass

    def to_dict(self):
        return {
            key: value
            for key, value in self.__dict__.items()
        }
#reporter class
class Reporter(BaseEntity):

    def __init__(self, id, name, email, team):
        self.id = id
        self.name = name
        self.email = email
        self.team = team

    def validate(self):
        if not self.name:
            raise ValueError("Name cannot be empty")

        if '@' not in self.email:
            raise ValueError("Invalid email")

class Issue(BaseEntity):

    ALLOWED_STATUSES = ["open", "in_progress", "resolved", "closed"]

    ALLOWED_PRIORITIES = ["low", "medium", "high", "critical"]

    def __init__(self, id, title, description, status, priority, reporter_id):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.reporter_id = reporter_id

    def validate(self):

        if not self.title:
            raise ValueError("Title cannot be empty")

        if self.status not in self.ALLOWED_STATUSES:
            raise ValueError("Invalid status")

        if self.priority not in self.ALLOWED_PRIORITIES:
            raise ValueError("Invalid priority")

    def describe(self):
        return f"{self.title} [{self.priority}]"
    def describe(self):
        return f"{self.title} [{self.priority}]"


# Create Reporter object
reporter = Reporter(
    1,
    "Nikitha",
    "nikitha@example.com",
    "Support"
)

# Create Issue object
issue = Issue(
    101,
    "Login not working",
    "User is unable to login",
    "open",
    "high",
    1
)
    def describe(self):
        return f"{self.title} [{self.priority}]"


# ADD THESE TWO CLASSES HERE

class CriticalIssue(Issue):

    def describe(self):
        return f"CRITICAL: {self.title}"


class LowPriorityIssue(Issue):

    def describe(self):
        return f"LOW PRIORITY: {self.title}"


# EXISTING TEST CODE — KEEP THIS

reporter = Reporter(
    1,
    "Nikitha",
    "nikitha@example.com",
    "Support"
)

# Validate objects
reporter.validate()
issue.validate()

# Print results
print(reporter.to_dict())
print(issue.to_dict())
print(issue.describe())