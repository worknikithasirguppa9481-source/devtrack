
import json
import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data")

os.makedirs(DATA_DIR, exist_ok=True)


def save_data(filename, data):

    file_path = os.path.join(DATA_DIR, filename)

    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)


def load_data(filename):

    file_path = os.path.join(DATA_DIR, filename)

    if not os.path.exists(file_path):
        return []

    with open(file_path, "r") as file:
        return json.load(file)

def add_reporter(reporter):

    reporters = load_data("reporters.json")

    for existing in reporters:
        if existing["id"] == reporter.id:
            raise ValueError(
                f"Reporter with ID {reporter.id} already exists"
            )

    reporters.append(reporter.to_dict())

    save_data("reporters.json", reporters)

def get_reporter_by_id(reporter_id):

    reporters = load_data("reporters.json")

    for reporter in reporters:
        if reporter["id"] == reporter_id:
            return reporter
    return None

    
def get_all_reporters():
    return load_data("reporters.json")
def add_issue(issue):

    issues = load_data("issues.json")

    for existing in issues:
        if existing["id"] == issue.id:
            raise ValueError(
                f"Issue with ID {issue.id} already exists"
            )

    issues.append(issue.to_dict())

    save_data("issues.json", issues)
def get_issue_by_id(issue_id):

    issues = load_data("issues.json")

    for issue in issues:
        if issue["id"] == issue_id:
            return issue

    return None
def get_all_issues():

    return load_data("issues.json")
def get_issues_by_status(status):

    issues = load_data("issues.json")

    filtered_issues = []

    for issue in issues:
        if issue["status"] == status:
            filtered_issues.append(issue)

    return filtered_issues