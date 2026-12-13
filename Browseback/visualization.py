
import matplotlib.pyplot as plt
import os


# Create charts folder if it does not exist
os.makedirs("charts", exist_ok=True)


# 1. Bar chart: Most visited websites
def plot_top_sites(top_sites):

    if not top_sites:
        print("No website data available.")
        return

    websites = [site for site, visits in top_sites]
    counts = [visits for site, visits in top_sites]

    plt.figure(figsize=(10, 5))
    plt.bar(websites, counts)

    plt.title("Most Visited Websites")
    plt.xlabel("Websites")
    plt.ylabel("Number of Visits")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig("charts/top_websites.png")
    plt.close()

    print("Top websites chart saved successfully!")


# 2. Line chart: Browsing activity timeline
def plot_activity_timeline(data):

    if data.empty:
        print("No browsing activity available.")
        return

    activity = data.groupby(
        data["timestamp"].dt.date
    ).size()

    plt.figure(figsize=(10, 5))
    plt.plot(activity.index.astype(str), activity.values, marker="o")

    plt.title("Browsing Activity Timeline")
    plt.xlabel("Date")
    plt.ylabel("Number of Visits")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("charts/activity_timeline.png")
    plt.close()

    print("Activity timeline chart saved successfully!")


# 3. Hourly activity chart
def plot_hourly_activity(hourly_data):

    if hourly_data.empty:
        print("No hourly activity available.")
        return

    plt.figure(figsize=(10, 5))
    plt.bar(hourly_data.index, hourly_data.values)

    plt.title("Browsing Activity by Hour")
    plt.xlabel("Hour of Day")
    plt.ylabel("Number of Visits")

    plt.xticks(range(0, 24))
    plt.tight_layout()

    plt.savefig("charts/hourly_activity.png")
    plt.close()

    print("Hourly activity chart saved successfully!")
