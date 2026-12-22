from pathlib import Path
import pandas as pd

def load_nasa_ames_1001(file_path):
    """
    Load a NASA Ames file type 1001 flight data file
    into pandas DataFrame. Original data not modified
    """
    file_path = Path(file_path)

    # Header information
    header_line_count = 168

    # Read header
    lines = file_path.read_text(encoding="utf-8", errors="replace").splitlines()

    first_line = lines[0].split()
    header_line_count = int(first_line[0])


    header_lines = lines[:header_line_count]
    header_text = "\n".join(header_lines)

    # Extract dependent variable names (48)
    depend_var_names = header_lines[-1].split()

    # Indpenedent variable is the Falcon DAQ time
    column_names = depend_var_names.copy()
    column_names[0] = "TIME_NP"

    if len(column_names) != 49:
        raise ValueError(f"Expected 49 column names, found {len(column_names)}")

    # Load measurement records
    data = pd.read_csv(
        file_path,
        sep=r"\s+",
        skiprows=header_line_count,
        header=None,
        names=column_names,
        na_values=[-9900.0]
    )
    if data.shape[1] != len(column_names):
        raise ValueError(
            f"Header has {len(column_names)} columns, "
            f"but data has {data.shape[1]} columns."
        )

    # collect basic information about the data ingestion
    metadata = {
        "source_file": file_path.name,
        "header_line_count": header_line_count,
        "record_count": len(data),
        "column_count": len(data.columns),
        "header_text": header_text
    }

    return data, metadata

if __name__ == "__main__":
    # Locate projet directory and data file
    project_root = Path(__file__).resolve().parents[1]

    data_file = (
        project_root / "Flight_Data" / "Raw" / "NCAR_DLR_Falcon" / "cmet_20140630a2.nas"
    )

    # run data ingestion
    flight_data, metadata = load_nasa_ames_1001(data_file)

        # Display the ingestion results.
    print("\nINGESTION SUMMARY")
    print("-----------------")
    print(f"Source file: {metadata['source_file']}")
    print(f"Records loaded: {metadata['record_count']}")
    print(f"Columns loaded: {metadata['column_count']}")

    print("\nFIRST FIVE RECORDS")
    print("------------------")
    print(flight_data.head())

    print("\nMISSING VALUES BY COLUMN")
    print("------------------------")
    print(flight_data.isna().sum())

    print("\nDATA TYPES")
    print("----------")
    print(flight_data.dtypes)