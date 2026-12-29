
from datetime import datetime

def main():
    print("=" * 45)
    print(" INDIA FRESHER JOB ASSISTANT")
    print("=" * 45)

    print("Status: System started successfully")
    print("Date:", datetime.now().strftime("%d-%m-%Y"))
    print("Target: Indian fresher software jobs")

    job_roles = [
        "Python Developer",
        "Junior Software Developer",
        "Java Developer",
        "Associate Software Engineer",
        "AI/ML Engineer",
        "Graduate Engineer Trainee"
    ]

    print("\nTarget job roles:")

    for role in job_roles:
        print("-", role)

    print("\nJob assistant is ready for development!")

if __name__ == "__main__":
    main()
