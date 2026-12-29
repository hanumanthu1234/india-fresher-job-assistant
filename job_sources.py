
import requests
import csv

API_URL = "https://employalert.com/api/public/v1/jobs"

JOB_ROLES = [
    "Python Developer",
    "Junior Software Developer",
    "Java Developer",
    "Associate Software Engineer",
    "AI ML Engineer",
    "Graduate Engineer Trainee"
]

def search_jobs(role):
    params = {
        "q": role,
        "fresher": "true",
        "posted_within_days": 7,
        "per_page": 20
    }

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=30
        )
        response.raise_for_status()

        data = response.json()
        return data.get("results", [])

    except requests.RequestException as error:
        print(f"Error searching {role}: {error}")
        return []

def main():
    all_jobs = {}

    for role in JOB_ROLES:
        print(f"\nSearching: {role}")

        jobs = search_jobs(role)

        print(f"Found: {len(jobs)} listings")

        for job in jobs:
            job_id = job.get("id")

            if job_id:
                all_jobs[job_id] = job

    filename = "jobs.csv"

    fields = [
        "title",
        "company",
        "city",
        "state",
        "experience",
        "posted_date",
        "job_url",
        "apply_url"
    ]

    with open(
        filename,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields
        )

        writer.writeheader()

        for job in all_jobs.values():
            hiring = job.get("hiring") or {}
            location = job.get("location") or {}
            experience = job.get("experience") or {}

            writer.writerow({
                "title": job.get("title", ""),
                "company": hiring.get("display", ""),
                "city": location.get("city", ""),
                "state": location.get("state", ""),
                "experience": experience.get("label", ""),
                "posted_date": job.get("posted_date", ""),
                "job_url": job.get("url", ""),
                "apply_url": job.get("apply_url", "")
            })

    print("\n================================")
    print("JOB SEARCH COMPLETED")
    print("Unique jobs:", len(all_jobs))
    print("Saved to:", filename)
    print("================================")

if __name__ == "__main__":
    main()
