
import pandas as pd

from analyzer import (
    load_history,
    prepare_history,
    search_keyword,
    search_date_range,
    get_top_sites,
    visits_by_hour,
    visits_by_day
)

from visualization import (
    plot_top_sites,
    plot_activity_timeline,
    plot_hourly_activity
)

from report import generate_all_reports


# Display application heading
def display_heading():
    print("\n" + "=" * 50)
    print("              BROWSEBACK")
    print("       WEB BROWSER HISTORY FORENSICS")
    print("=" * 50)


# Display main menu
def display_menu():
    print("\n1. Load Browser History")
    print("2. View Browsing History")
    print("3. Search by Keyword")
    print("4. Search by Date Range")
    print("5. View Most Visited Websites")
    print("6. Analyse Browsing Activity")
    print("7. Generate Charts")
    print("8. Export Forensic Reports")
    print("9. Exit")


# Display browsing records
def view_history(data):
    if data.empty:
        print("No browsing records available.")
        return

    print("\nBROWSING HISTORY")
    print(data.to_string(index=False))


# Display top websites
def show_top_sites(data):
    top_sites = get_top_sites(data)

    if not top_sites:
        print("No website data available.")
        return

    print("\nMOST VISITED WEBSITES")

    for site, count in top_sites:
        print(f"{site}: {count} visits")


# Analyse browsing activity
def analyse_activity(data):
    if data.empty:
        print("No data available.")
        return

    print("\nBROWSING ACTIVITY ANALYSIS")
    print("Total visits:", len(data))

    print("\nVisits by Hour:")
    print(visits_by_hour(data))

    print("\nVisits by Day:")
    print(visits_by_day(data))


# Main application
def main():

    display_heading()

    data = pd.DataFrame()

    while True:

        display_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            data = load_history()
            data = prepare_history(data)

            if not data.empty:
                print("Total records loaded:", len(data))

        elif choice == "2":

            view_history(data)

        elif choice == "3":

            keyword = input("Enter keyword: ").strip()

            if keyword:
                results = search_keyword(data, keyword)

                print("\nSEARCH RESULTS")
                if results.empty:
                    print("No matching records found.")
                else:
                    print(results.to_string(index=False))
            else:
                print("Please enter a keyword.")

        elif choice == "4":

            try:
                start = input("Enter start date (YYYY-MM-DD): ")
                end = input("Enter end date (YYYY-MM-DD): ")

                results = search_date_range(data, start, end)

                print("\nDATE RANGE RESULTS")
                if results.empty:
                    print("No records found.")
                else:
                    print(results.to_string(index=False))

            except (ValueError, TypeError):
                print("Invalid date. Please use YYYY-MM-DD.")

        elif choice == "5":

            show_top_sites(data)

        elif choice == "6":

            analyse_activity(data)

        elif choice == "7":

            if data.empty:
                print("Please load browser history first.")
            else:
                top_sites = get_top_sites(data)

                plot_top_sites(top_sites)
                plot_activity_timeline(data)
                plot_hourly_activity(visits_by_hour(data))

                print("\nAll charts have been generated.")
                print("Check the charts folder.")

        elif choice == "8":

            if data.empty:
                print("Please load browser history first.")
            else:
                top_sites = get_top_sites(data)

                generate_all_reports(data, top_sites)

                print("\nReports are saved in the output folder.")

        elif choice == "9":

            print("\nThank you for using BrowseBack!")
            break

        else:

            print("Invalid choice. Please select 1 to 9.")


# Start application
if __name__ == "__main__":
    main()
