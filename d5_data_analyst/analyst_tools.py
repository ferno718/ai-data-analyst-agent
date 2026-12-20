
import json
import re
from pathlib import Path

import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from config import (
    DATA_FOLDER,
    CHART_FOLDER,
    CLEANED_FOLDER,
    MAX_DATASET_ROWS,
    MAX_PREVIEW_ROWS
)


def load_dataset(filename):

    if not isinstance(filename, str):
        raise ValueError("Invalid filename.")

    if Path(filename).name != filename:
        raise ValueError("Only filenames are accepted.")

    if Path(filename).suffix.lower() not in [".csv", ".xlsx"]:
        raise ValueError("Only CSV and XLSX files are supported.")

    path = (DATA_FOLDER / filename).resolve()

    if path.parent != DATA_FOLDER.resolve():
        raise ValueError("Invalid dataset location.")

    if not path.is_file():
        raise FileNotFoundError(f"{filename} not found.")

    if path.suffix.lower() == ".csv":
        df = pd.read_csv(path)
    else:
        df = pd.read_excel(path)

    if df.empty:
        raise ValueError("Dataset is empty.")

    if len(df) > MAX_DATASET_ROWS:
        raise ValueError("Dataset exceeds row limit.")

    return df


def safe_json(data):

    return json.dumps(data, default=str, indent=2)


def inspect_dataset(filename):

    df = load_dataset(filename)

    result = {
        "filename": filename,
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": list(df.columns),
        "data_types": {
            col: str(dtype)
            for col, dtype in df.dtypes.items()
        },
        "preview": df.head(
            MAX_PREVIEW_ROWS
        ).to_dict(orient="records")
    }

    return safe_json(result)


def missing_values(filename):

    df = load_dataset(filename)

    missing = df.isnull().sum()

    result = {
        "total_missing": int(missing.sum()),
        "columns": {
            col: int(value)
            for col, value in missing.items()
        }
    }

    return safe_json(result)


def duplicate_analysis(filename):

    df = load_dataset(filename)

    result = {
        "total_rows": len(df),
        "duplicate_rows": int(
            df.duplicated().sum()
        ),
        "unique_rows": int(
            len(df.drop_duplicates())
        )
    }

    return safe_json(result)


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
        raise ValueError("Column not found.")

    counts = df[column].value_counts(
        dropna=False
    ).head(20)

    return safe_json({
        "column": column,
        "counts": {
            str(key): int(value)
            for key, value in counts.items()
        }
    })


def top_categories(
    filename,
    category_column,
    value_column
):

    df = load_dataset(filename)

    if category_column not in df.columns:
        raise ValueError("Category column not found.")

    if value_column not in df.columns:
        raise ValueError("Value column not found.")

    if not pd.api.types.is_numeric_dtype(
        df[value_column]
    ):
        raise ValueError("Value column must be numeric.")

    result = (
        df.groupby(category_column)[value_column]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .round(2)
    )

    return result.to_json()


def correlation_analysis(filename):

    df = load_dataset(filename)

    numerical = df.select_dtypes(
        include="number"
    )

    if numerical.shape[1] < 2:
        return "At least two numerical columns are required."

    result = numerical.corr().round(3)

    return result.to_json()


def group_analysis(
    filename,
    category_column,
    value_column
):

    df = load_dataset(filename)

    if category_column not in df.columns:
        raise ValueError("Category column not found.")

    if value_column not in df.columns:
        raise ValueError("Value column not found.")

    if not pd.api.types.is_numeric_dtype(
        df[value_column]
    ):
        raise ValueError("Value column must be numeric.")

    result = (
        df.groupby(category_column)[value_column]
        .agg(["count", "sum", "mean", "min", "max"])
        .round(2)
        .sort_values("sum", ascending=False)
    )

    return result.to_json()


def clean_dataset(
    filename,
    remove_duplicates=False,
    fill_numeric_missing=False
):

    df = load_dataset(filename)

    original_rows = len(df)
    original_missing = int(df.isnull().sum().sum())

    if remove_duplicates:
        df = df.drop_duplicates()

    if fill_numeric_missing:

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns

        for column in numeric_columns:

            median = df[column].median()

            if pd.notna(median):
                df[column] = df[column].fillna(median)

    output_name = (
        Path(filename).stem + "_cleaned.csv"
    )

    output_path = CLEANED_FOLDER / output_name

    df.to_csv(output_path, index=False)

    result = {
        "original_rows": original_rows,
        "cleaned_rows": len(df),
        "original_missing_values": original_missing,
        "remaining_missing_values": int(
            df.isnull().sum().sum()
        ),
        "cleaned_file": output_name,
        "note": (
            "The original dataset was not overwritten. "
            "Numeric missing values were filled with medians "
            "only when requested. Categorical missing values "
            "were left unchanged."
        )
    }

    return safe_json(result)


def generate_chart(
    filename,
    x_column,
    y_column,
    chart_type="bar"
):

    df = load_dataset(filename)

    if x_column not in df.columns:
        raise ValueError("X column not found.")

    if y_column and y_column not in df.columns:
        raise ValueError("Y column not found.")

    if chart_type not in ["bar", "line", "scatter", "histogram"]:
        raise ValueError("Unsupported chart type.")

    safe_name = re.sub(
        r"[^a-zA-Z0-9_-]",
        "_",
        Path(filename).stem
    )

    output_name = (
        f"{safe_name}_{chart_type}.png"
    )

    output_path = CHART_FOLDER / output_name

    plt.figure(figsize=(10, 6))

    if chart_type == "bar":

        if not y_column:
            raise ValueError("Bar chart requires Y column.")

        grouped = df.groupby(x_column)[y_column].sum()

        grouped.plot(kind="bar")

    elif chart_type == "line":

        if not y_column:
            raise ValueError("Line chart requires Y column.")

        plt.plot(df[x_column], df[y_column])

    elif chart_type == "scatter":

        if not y_column:
            raise ValueError("Scatter chart requires Y column.")

        plt.scatter(df[x_column], df[y_column])

    elif chart_type == "histogram":

        if not pd.api.types.is_numeric_dtype(df[x_column]):
            raise ValueError("Histogram requires a numeric X column.")

        df[x_column].dropna().plot(kind="hist", bins=15)

    plt.title(f"{chart_type.title()} Analysis")
    plt.xlabel(x_column)

    if y_column:
        plt.ylabel(y_column)

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(output_path)
    plt.close()

    return safe_json({
        "chart_created": True,
        "chart_file": output_name,
        "chart_path": str(output_path)
    })


TOOLS = {
    "inspect_dataset": inspect_dataset,
    "missing_values": missing_values,
    "duplicate_analysis": duplicate_analysis,
    "numerical_summary": numerical_summary,
    "category_summary": category_summary,
    "top_categories": top_categories,
    "correlation_analysis": correlation_analysis,
    "group_analysis": group_analysis,
    "clean_dataset": clean_dataset,
    "generate_chart": generate_chart
}


def execute_tool(tool_name, arguments):

    if tool_name not in TOOLS:
        return "Error: Unknown tool."

    if not isinstance(arguments, dict):
        return "Error: Invalid arguments."

    try:
        result = TOOLS[tool_name](**arguments)
        return str(result)

    except (
        ValueError,
        FileNotFoundError,
        TypeError,
        KeyError,
        ZeroDivisionError,
        pd.errors.ParserError
    ) as error:

        return f"Tool error: {error}"

    except Exception as error:

        return f"Unexpected tool error: {error}"