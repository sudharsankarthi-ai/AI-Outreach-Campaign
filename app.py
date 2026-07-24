from csv_handler import load_leads
from email_generator import generate_email
from email_sender import send_email
from file_manager import save_email
from campaign_report import (
    initialize_report,
    log_campaign
)
from logger import logger


def main():
    logger.info("Application started")

    # Initialize campaign report
    initialize_report()

    try:
        # Load leads from CSV
        leads = load_leads("data/leads.csv")

        print("\n=== Leads Loaded Successfully ===\n")

        # Process each lead
        for index, lead in leads.iterrows():

            subject = ""
            filepath = ""

            try:
                logger.info(
                    f"Generating email for {lead['Name']} at {lead['Company']}"
                )

                # Generate AI email
                subject, body = generate_email(lead)

                # Save email to file
                filepath = save_email(
                    lead,
                    subject,
                    body
                )

                logger.info(f"Email saved to {filepath}")

                # Display email preview
                print("=" * 60)
                print(f"Email #{index + 1}")
                print("=" * 60)

                print(f"To      : {lead['Email']}")
                print(f"Subject : {subject}")

                print("\nBody:\n")
                print(body)

                print("=" * 60)

                # Ask for approval
                choice = input("Send this email? (Y/N): ").strip().lower()

                if choice == "y":

                    logger.info(f"Sending email to {lead['Email']}")

                    send_email(
                        recipient=lead["Email"],
                        subject=subject,
                        body=body
                    )

                    logger.info(
                        f"Email processed successfully for {lead['Email']}"
                    )

                    # Save campaign report
                    log_campaign(
                        lead,
                        subject,
                        "Processed",
                        filepath
                    )

                    print("✅ Email processed successfully!\n")

                else:

                    logger.info(f"Email skipped for {lead['Email']}")

                    # Save campaign report
                    log_campaign(
                        lead,
                        subject,
                        "Skipped",
                        filepath
                    )

                    print("❌ Email skipped.\n")

            except Exception as e:

                logger.error(
                    f"Failed processing {lead['Email']}: {e}"
                )

                # Save failed campaign
                log_campaign(
                    lead,
                    subject,
                    "Failed",
                    filepath
                )

                print(f"\n❌ Error processing {lead['Email']}")
                print(f"Actual Error: {e}")
                print("Skipping to next lead...\n")

        logger.info("Application finished successfully")

    except Exception as e:

        logger.critical(f"Application failed: {e}")

        print("\n❌ A critical error occurred.")
        print(e)


if __name__ == "__main__":
    main()