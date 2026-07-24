import os
import re


def save_email(lead, subject, body):
    """
    Save the generated email to a text file.
    """

    # Create output folder
    os.makedirs("output/emails", exist_ok=True)

    # Safe filename
    filename = (
        f"{lead['Name']}_{lead['Company']}"
        .lower()
        .replace(" ", "_")
    )

    filename = re.sub(r"[^a-z0-9_]", "", filename)

    filepath = f"output/emails/{filename}.txt"

    with open(filepath, "w", encoding="utf-8") as file:

        file.write(f"To: {lead['Email']}\n\n")

        file.write(f"Subject: {subject}\n")

        file.write("\n")

        file.write("=" * 60)

        file.write("\n\n")

        file.write(body)

    return filepath