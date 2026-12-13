
import pandas as pd
import json
import os
from datetime import datetime


# Create output folder
os.makedirs("output", exist_ok=True)


# Export analysed history to CSV
def export_csv(data):

    if data.empty:
        print("No data available to export.")
        return

    filename = "output/browser_history_report.csv"

    data.to_csv(filename, index=False)

    print("CSV report exported successfully!")


# Export findings to JSON
def export_json(data, top_sites):

    if data.empty:
        print("No data available to export.")
        return

    report_data = {
        "report_title": "BrowseBack Forensic Report",
        "generated_on": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        "total_visits": len(data),
        "top_websites": [
            {
                "website": site,
                "visits": count
            }
            for site, count in top_sites
        ],
        "browsing_records": data.astype(str).to_dict(
            orient="records"
        )
    }

    filename = "output/browser_history_report.json"

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(report_data, file, indent=4)

    print("JSON report exported successfully!")


# Generate readable text report
def generate_text_report(data, top_sites):

    if data.empty:
        print("No data available for the report.")
        return

    filename = "output/forensic_report.txt"

    with open(filename, "w", encoding="utf-8") as file:

        file.write("BROWSEBACK - FORENSIC REPORT\n")
        file.write("=" * 40 + "\n\n")

        file.write(
            "Generated on: "
            + datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            + "\n"
        )

        file.write(
            f"Total browsing records: {len(data)}\n\n"
        )

        file.write("MOST VISITED WEBSITES\n")
        file.write("-" * 30 + "\n")

        for site, count in top_sites:
            file.write(f"{site}: {count} visits\n")

        file.write("\nBROWSING RECORDS\n")
        file.write("-" * 30 + "\n")

        file.write(data.to_string(index=False))

        file.write(
            "\n\nNote: This report describes the supplied "
            "sample data and does not establish user intent."
        )

    print("Text forensic report generated successfully!")


# Generate all reports
def generate_all_reports(data, top_sites):

    export_csv(data)
    export_json(data, top_sites)
    generate_text_report(data, top_sites)
