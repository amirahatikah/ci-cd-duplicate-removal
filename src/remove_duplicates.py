
import pandas as pd
from pathlib import Path


def remove_duplicates(input_file, output_file):

    df = pd.read_csv(input_file)

    cleaned_df = df.drop_duplicates()

    cleaned_df.to_csv(output_file, index=False)

    return cleaned_df


if __name__ == "__main__":

    project_dir = Path(__file__).resolve().parent.parent

    input_file = project_dir / "data" / "dataset.csv"
    output_file = project_dir / "data" / "processed_dataset.csv"

    cleaned_df = remove_duplicates(input_file, output_file)

    print("Duplicate Removal Completed!")
    print("Original Rows:", len(pd.read_csv(input_file)))
    print("Processed Rows:", len(cleaned_df))
    print("Duplicates Removed:",
          len(pd.read_csv(input_file)) - len(cleaned_df))
