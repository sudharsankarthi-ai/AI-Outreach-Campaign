import csv
import os
from datetime import datetime


REPORT_FILE = "output/campaign_report.csv"


def initialize_report():
    """
    Create the report file with headers if it doesn't exist.
    """

    os.makedirs("output", exist_ok=True)

    if not os.path.exists(REPORT_FILE):

        with open(REPORT_FILE, "w", newline="", encoding="utf-8") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Timestamp",
                "Name",
                "Company",
                "Email",
                "Subject",
                "Status",
                "Saved File"
            ])


def log_campaign(
    lead,
    subject,
    status,
    filepath
):

    with open(REPORT_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            lead["Name"],
            lead["Company"],
            lead["Email"],
            subject,
            status,
            filepath
        ])