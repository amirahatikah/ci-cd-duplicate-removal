
import pandas as pd
from pathlib import Path
import sys

# Import the duplicate removal function
sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from remove_duplicates import remove_duplicates


def test_remove_duplicates(tmp_path):

    # Create sample dataset
    data = {
        "Name": ["Ali", "Siti", "Ali", "John"],
        "Age": [25, 30, 25, 40]
    }

    df = pd.DataFrame(data)

    # Save sample dataset
    input_file = tmp_path / "input.csv"
    output_file = tmp_path / "output.csv"

    df.to_csv(input_file, index=False)

    # Execute duplicate removal
    cleaned_df = remove_duplicates(
        input_file,
        output_file
    )

    # Validate results
    assert len(cleaned_df) == 3
    assert cleaned_df.duplicated().sum() == 0
    assert output_file.exists()


def test_no_duplicates_remain(tmp_path):

    df = pd.DataFrame({
        "Name": ["Ali", "Siti", "John"],
        "Age": [25, 30, 40]
    })

    input_file = tmp_path / "input.csv"
    output_file = tmp_path / "output.csv"

    df.to_csv(input_file, index=False)

    cleaned_df = remove_duplicates(
        input_file,
        output_file
    )

    assert len(cleaned_df) == 3
    assert not cleaned_df.duplicated().any()

