from modules.data_processing import load_data, clean_data, feature_engineering, save_processed_data


def run_pipeline():

    # Load data
    df = load_data("data/diwali_campaign_raw.csv")

    # Clean data
    df = clean_data(df)

    # Feature engineering
    df = feature_engineering(df)

    # Save processed data
    save_processed_data(df, "processed_data/cleaned_data.csv")


if __name__ == "__main__":
    run_pipeline()