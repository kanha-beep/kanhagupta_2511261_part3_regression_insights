from pathlib import Path

import pandas as pd


ROOT = Path(r"D:\study\Coding\JS\Projects_Company\Assignment_five")
DATA_PATH = ROOT / "data" / "part3" / "business_regression_data.xlsx"
OUT_DIR = ROOT / "tmp_part3_build"


def build_cleaned_outputs() -> None:
    OUT_DIR.mkdir(exist_ok=True)

    df = pd.read_excel(DATA_PATH, sheet_name="store_performance")
    df["month"] = pd.to_datetime(df["month"])

    original_export = df.copy()
    original_export["month"] = original_export["month"].dt.strftime("%Y-%m-%d")

    cleaned_export = df.copy()
    cleaned_export["month"] = cleaned_export["month"].dt.strftime("%Y-%m-%d")
    cleaned_export["competitor_distance_missing"] = cleaned_export["competitor_distance_km"].isna().astype(int)
    cleaned_export["customer_rating_missing"] = cleaned_export["customer_rating"].isna().astype(int)
    cleaned_export["used_in_multiple_regression"] = 1
    cleaned_export.loc[
        cleaned_export["competitor_distance_km"].isna() | cleaned_export["customer_rating"].isna(),
        "used_in_multiple_regression",
    ] = 0

    dummy_export = cleaned_export[["store_id", "month", "region", "store_type"]].copy()
    region_dummies = pd.get_dummies(cleaned_export["region"], prefix="region", dtype=int)
    store_dummies = pd.get_dummies(cleaned_export["store_type"], prefix="store_type", dtype=int)

    if "region_East" in region_dummies.columns:
        region_dummies = region_dummies.drop(columns=["region_East"])
    if "store_type_Airport" in store_dummies.columns:
        store_dummies = store_dummies.drop(columns=["store_type_Airport"])

    dummy_export = pd.concat([dummy_export, region_dummies, store_dummies], axis=1)

    original_export.to_csv(OUT_DIR / "original_dataset.csv", index=False)
    cleaned_export.to_csv(OUT_DIR / "cleaned_prepared_data.csv", index=False)
    dummy_export.to_csv(OUT_DIR / "dummy_variables.csv", index=False)


if __name__ == "__main__":
    build_cleaned_outputs()
