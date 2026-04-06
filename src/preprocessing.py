import pandas as pd

def load_and_clean_data():

    print("Loading dataset...")

    df = pd.read_csv(
        "data/raw/household_power_consumption.txt",
        sep=';',
        low_memory=False
    )

    print("Cleaning data...")

    # Replace missing values
    df.replace('?', pd.NA, inplace=True)
    df.dropna(inplace=True)

    # Convert columns to float
    cols = [
        'Global_active_power',
        'Global_reactive_power',
        'Voltage',
        'Global_intensity',
        'Sub_metering_1',
        'Sub_metering_2',
        'Sub_metering_3'
    ]

    df[cols] = df[cols].astype(float)

    # Create datetime
    df['Datetime'] = pd.to_datetime(
        df['Date'] + ' ' + df['Time'],
        dayfirst=True
    )

    df.set_index('Datetime', inplace=True)

    # Feature engineering
    df['hour'] = df.index.hour
    df['day'] = df.index.dayofweek
    df['month'] = df.index.month

    df['is_weekend'] = df['day'].apply(lambda x: 1 if x >= 5 else 0)
    df['is_peak'] = df['hour'].apply(lambda x: 1 if 18 <= x <= 22 else 0)

    # Save cleaned data
    df.to_csv("data/processed/cleaned_data.csv")

    print("✅ Data cleaned and saved successfully!")

    return df


if __name__ == "__main__":
    load_and_clean_data()