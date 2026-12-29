
import csv

INPUT_FILE = "jobs.csv"
OUTPUT_FILE = "filtered_jobs.csv"

ALLOWED_ROLES = [
    "python developer",
    "software developer",
    "software engineer",
    "java developer",
    "associate software engineer",
    "ai/ml engineer",
    "machine learning engineer",
    "graduate engineer trainee"
]

EXCLUDED_WORDS = [
    "senior",
    "lead",
    "principal",
    "manager",
    "director",
    "architect"
]

def is_relevant(job):

    title = job.get("title", "").lower()
    experience = job.get("experience", "").lower()
    location = (
        job.get("city", "") + " " +
        job.get("state", "")
    ).lower()

    if not any(role in title for role in ALLOWED_ROLES):
        return False

    if any(word in title for word in EXCLUDED_WORDS):
        return False

    if experience and not any(
        word in experience
        for word in ["fresher", "entry", "0", "1", "graduate"]
    ):
        return False

    if location and not any(
        word in location
        for word in ["india", "remote", "hyderabad",
                     "bangalore", "bengaluru", "chennai",
                     "pune", "vijayawada", "visakhapatnam",
                     "bhimavaram"]
    ):
        return False

    return True

def main():

    with open(INPUT_FILE, encoding="utf-8") as file:
        jobs = list(csv.DictReader(file))

    filtered = [
        job for job in jobs if is_relevant(job)
    ]

    if jobs:
        fields = list(jobs[0].keys())

        with open(
            OUTPUT_FILE, "w", newline="", encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(
                file, fieldnames=fields
            )
            writer.writeheader()
            writer.writerows(filtered)

    print("Total jobs:", len(jobs))
    print("Relevant jobs:", len(filtered))
    print("Saved:", OUTPUT_FILE)

if __name__ == "__main__":
    main()
