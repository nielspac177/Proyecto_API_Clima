import os
import pandas as pd

def print_header(title):
    """Prints a formatted header."""
    print("\n" + "=" * 50)
    print(f" {title}")
    print("=" * 50 + "\n")

def ensure_directories(dirs):
    """Ensures that the specified directories exist."""
    for d in dirs:
        if not os.path.exists(d):
            os.makedirs(d)
            print(f"Created directory: {d}")

def save_dataframe_to_excel(df, file_path, sheet_name='Sheet1'):
    """Saves a pandas DataFrame to an Excel file, appending if possible or creating new."""
    try:
        if os.path.exists(file_path):
            with pd.ExcelWriter(file_path, mode='a', if_sheet_exists='replace') as writer:
                 df.to_excel(writer, sheet_name=sheet_name, index=False)
        else:
             df.to_excel(file_path, sheet_name=sheet_name, index=False)
        print(f"Data saved to {file_path} in sheet '{sheet_name}'")
    except Exception as e:
        print(f"Error saving to Excel: {e}")
        # Fallback if append fails or other issues, try simple write
        try:
             df.to_excel(file_path, sheet_name=sheet_name, index=False)
             print(f"Data saved to {file_path} in sheet '{sheet_name}' (overwrite)")
        except Exception as e2:
             print(f"Critical error saving excel: {e2}")


