from pathlib import Path
import pandas as pd


PROJECTS_URL = "https://raw.githubusercontent.com/GokuMohandas/Made-With-ML/main/datasets/projects.csv"
TAGS_URL = "https://raw.githubusercontent.com/GokuMohandas/Made-With-ML/main/datasets/tags.csv"

BASE_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_FILE = PROCESSED_DIR / "project_features.parquet"


def build_feature_dataset() -> pd.DataFrame:
    projects = pd.read_csv(PROJECTS_URL)
    tags = pd.read_csv(TAGS_URL)

    # tags.csv has no id column, so align tags with projects by row order.
    projects = projects.reset_index(drop=True)
    tags = tags.reset_index(drop=True)

    df = pd.concat([projects, tags], axis=1)

    df["event_timestamp"] = pd.to_datetime(df["created_on"], utc=True)
    df["project_text"] = (
        df["title"].fillna("") + " " + df["description"].fillna("")
    ).str.strip()

    df = df[["id", "event_timestamp", "project_text", "tag"]]
    df = df.rename(
        columns={
            "id": "project_id",
            "tag": "project_tag",
        }
    )

    return df


def main() -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    df = build_feature_dataset()
    df.to_parquet(OUTPUT_FILE, index=False)

    print(f"Saved {len(df)} feature rows to {OUTPUT_FILE}")
    print(df.head())


if __name__ == "__main__":
    main()