from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw")

for file in sorted(RAW_DIR.iterdir()):

    if file.suffix.lower() not in [".csv", ".xlsx", ".xls"]:
        continue

    print("\n" + "=" * 70)
    print(f"FILE: {file.name}")
    print(f"SIZE: {file.stat().st_size / 1024:,.2f} KB")
    print("=" * 70)

    try:
        if file.suffix.lower() == ".csv":
            df = pd.read_csv(file)

            print(f"Rows: {len(df):,}")
            print(f"Columns: {len(df.columns)}")
            print("\nColumn names:")
            print(df.columns.tolist())
            print("\nSample records:")
            print(df.head(5).to_string(index=False))
            print("\nMissing values:")
            print(df.isna().sum())

        else:
            workbook = pd.ExcelFile(file)

            print("\nAvailable worksheets:")
            print(workbook.sheet_names)

            for sheet in workbook.sheet_names:
                df = pd.read_excel(
                    workbook,
                    sheet_name=sheet,
                    header=None,
                    nrows=10
                )

                print(f"\nWORKSHEET: {sheet}")
                print("-" * 50)
                print(df.to_string(index=False, header=False))

    except Exception as e:
        print(f"ERROR: {e}")

print("\nDATA INSPECTION COMPLETE")