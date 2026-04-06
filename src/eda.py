import pandas as pd
import matplotlib.pyplot as plt

def perform_eda():

    df = pd.read_csv("data/processed/cleaned_data.csv")

    print("Generating graphs...")

    # Hour vs Consumption
    plt.figure()
    df.groupby('hour')['Global_active_power'].mean().plot()
    plt.title("Power vs Hour")
    plt.savefig("outputs/graphs/hourly.png")

    # Day vs Consumption
    plt.figure()
    df.groupby('day')['Global_active_power'].mean().plot()
    plt.title("Power vs Day")
    plt.savefig("outputs/graphs/daily.png")

    # Peak vs Non-Peak
    plt.figure()
    df.groupby('is_peak')['Global_active_power'].mean().plot(kind='bar')
    plt.title("Peak vs Non-Peak")
    plt.savefig("outputs/graphs/peak.png")

    print("✅ Graphs saved!")


if __name__ == "__main__":
    perform_eda()