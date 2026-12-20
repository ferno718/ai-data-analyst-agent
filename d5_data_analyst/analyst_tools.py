
import json
from pathlib import Path

import pandas as pd

from config import DATA_FOLDER, MAX_ROWS_TO_DISPLAY


# Only load CSV files from our project's data folder.
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = (BASE_DIR / DATA_FOLDER).resolve()


def load_dataset(filename):

    if not isinstance(filename, str):
        raise ValueError("Filename must be text.")

    if not filename.lower().endswith(".csv"):
        raise ValueError("Only CSV files are supported.")

    path = (DATA_DIR / filename).resolve()

    # Prevent accessing files outside the data folder.
    if path.parent != DATA_DIR:
        raise ValueError("Invalid dataset path.")

    if not path.is_file():
        raise FileNotFoundError(
            f"Dataset not found: {filename}"
        )

    df = pd.read_csv(path)

    if df.empty:
        raise ValueError("The dataset is empty.")

    if len(df) > 100000:
        raise ValueError("Dataset exceeds the 100,000-row limit.")

    return df


def inspect_dataset(filename):

    df = load_dataset(filename)

    information = {
        "filename": filename,
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": list(df.columns),
        "data_types": {
            column: str(dtype)
            for column, dtype in df.dtypes.items()
        },
        "preview": df.head(
            MAX_ROWS_TO_DISPLAY
        ).to_dict(orient="records")
    }

    return json.dumps(information, default=str)


def missing_values(filename):

    df = load_dataset(filename)

    missing = df.isnull().sum()

    result = {
        "filename": filename,
        "missing_values": {
            column: int(count)
            for column, count in missing.items()
        },
        "total_missing": int(missing.sum())
    }

    return json.dumps(result)


def numerical_summary(filename):

    df = load_dataset(filename)

    numerical = df.select_dtypes(
        include="number"
    )

    if numerical.empty:
        return "No numerical columns found."

    summary = numerical.describe().round(2)

    return summary.to_json()


def category_summary(filename, column):

    df = load_dataset(filename)

    if column not in df.columns:
        raise ValueError(
            f"Column '{column}' does not exist."
        )

    if pd.api.types.is_numeric_dtype(df[column]):
        raise ValueError(
            "Choose a categorical/text column."
        )

    counts = (
        df[column]
        .value_counts(dropna=False)
        .head(20)
    )

    result = {
        "column": column,
        "category_counts": {
            str(key): int(value)
            for key, value in counts.items()
        }
    }

    return json.dumps(result)


def top_categories(filename, category_column, value_column):

    df = load_dataset(filename)

    if category_column not in df.columns:
        raise ValueError("Category column not found.")

    if value_column not in df.columns:
        raise ValueError("Value column not found.")

    if not pd.api.types.is_numeric_dtype(df[value_column]):
        raise ValueError("Value column must be numerical.")

    result = (
        df.groupby(category_column)[value_column]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .round(2)
    )

    return result.to_json()


# Available tools
TOOLS = {
    "inspect_dataset": inspect_dataset,
    "missing_values": missing_values,
    "numerical_summary": numerical_summary,
    "category_summary": category_summary,
    "top_categories": top_categories
}


def execute_tool(tool_name, arguments):

    if tool_name not in TOOLS:
        return "Error: Unknown tool."

    if not isinstance(arguments, dict):
        return "Error: Invalid arguments."

    try:
        return TOOLS[tool_name](**arguments)

    except (
        ValueError,
        FileNotFoundError,
        TypeError,
        KeyError,
        pd.errors.ParserError
    ) as error:

        return f"Tool error: {error}"

    except Exception as error:

        return f"Unexpected tool error: {error}"