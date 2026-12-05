from django.views.decorators.csrf import csrf_exempt
import json
from django.http import JsonResponse

from .models import (
    Reporter,
    Issue,
    CriticalIssue,
    LowPriorityIssue
)

from .storage import (
    get_all_reporters,
    get_reporter_by_id,
    add_reporter,
    get_all_issues,
    get_issue_by_id,
    get_issues_by_status,
    add_issue
)


# ---------------- REPORTER APIs ----------------

@csrf_exempt
def reporter_list(request):

    if request.method == "GET":

        reporter_id = request.GET.get("id")

        if reporter_id:
            try:
                reporter_id = int(reporter_id)
            except ValueError:
                return JsonResponse(
                    {"error": "Invalid reporter ID"},
                    status=400
                )

            reporter = get_reporter_by_id(reporter_id)

            if reporter is None:
                return JsonResponse(
                    {"error": "Reporter not found"},
                    status=404
                )

            return JsonResponse(reporter)

        return JsonResponse({
            "reporters": get_all_reporters()
        })

    elif request.method == "POST":

        try:
            data = json.loads(request.body)

            reporter = Reporter(
                data["id"],
                data["name"],
                data["email"],
                data["team"]
            )

            reporter.validate()
            add_reporter(reporter)

            return JsonResponse(
                reporter.to_dict(),
                status=201
            )

        except (KeyError, ValueError, json.JSONDecodeError) as error:
            return JsonResponse(
                {"error": str(error)},
                status=400
            )

    return JsonResponse(
        {"error": "Method not allowed"},
        status=405
    )


def reporter_detail(request, reporter_id):

    if request.method != "GET":
        return JsonResponse(
            {"error": "Only GET method is allowed"},
            status=405
        )

    reporter = get_reporter_by_id(reporter_id)

    if reporter is None:
        return JsonResponse(
            {"error": "Reporter not found"},
            status=404
        )

    return JsonResponse(reporter)


# ---------------- ISSUE APIs ----------------

@csrf_exempt
def issue_list(request):

    if request.method == "GET":

        issue_id = request.GET.get("id")
        status = request.GET.get("status")

        if issue_id:
            try:
                issue_id = int(issue_id)
            except ValueError:
                return JsonResponse(
                    {"error": "Invalid issue ID"},
                    status=400
                )

            issue = get_issue_by_id(issue_id)

            if issue is None:
                return JsonResponse(
                    {"error": "Issue not found"},
                    status=404
                )

            return JsonResponse(issue)

        if status:
            issues = get_issues_by_status(status)

            return JsonResponse({
                "issues": issues
            })

        return JsonResponse({
            "issues": get_all_issues()
        })

    elif request.method == "POST":

        try:
            data = json.loads(request.body)

            priority = data["priority"].lower()

            if priority == "critical":

                issue = CriticalIssue(
                    data["id"],
                    data["title"],
                    data["description"],
                    data["status"],
                    data["reporter_id"]
                )

            elif priority == "low":

                issue = LowPriorityIssue(
                    data["id"],
                    data["title"],
                    data["description"],
                    data["status"],
                    data["reporter_id"]
                )

            else:

                issue = Issue(
                    data["id"],
                    data["title"],
                    data["description"],
                    data["status"],
                    priority,
                    data["reporter_id"]
                )

            issue.validate()
            add_issue(issue)

            return JsonResponse(
                issue.to_dict(),
                status=201
            )

        except (KeyError, ValueError, json.JSONDecodeError) as error:
            return JsonResponse(
                {"error": str(error)},
                status=400
            )

    return JsonResponse(
        {"error": "Method not allowed"},
        status=405
    )
