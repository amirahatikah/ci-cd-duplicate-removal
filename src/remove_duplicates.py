
import pandas as pd
from pathlib import Path


def remove_duplicates(input_file, output_file):

    # Read original dataset
    df = pd.read_csv(input_file)

    # Remove duplicate rows
    cleaned_df = df.drop_duplicates()

    # Save cleaned dataset
    cleaned_df.to_csv(output_file, index=False)

    return cleaned_df


if __name__ == "__main__":

    # Define project paths
    project_dir = Path(__file__).resolve().parent.parent

    input_file = project_dir / "data" / "dataset.csv"
    output_file = project_dir / "data" / "processed_dataset.csv"

    # Execute duplicate removal
    cleaned_df = remove_duplicates(input_file, output_file)

    print("Duplicate Removal Completed!")
    print("Original dataset rows:", len(pd.read_csv(input_file)))
    print("Processed dataset rows:", len(cleaned_df))
    print("Duplicates removed:",
          len(pd.read_csv(input_file)) - len(cleaned_df))
    
# Updated for CI/CD demonstration
