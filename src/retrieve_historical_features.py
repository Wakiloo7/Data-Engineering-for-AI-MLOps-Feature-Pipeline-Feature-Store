from pathlib import Path
import pandas as pd
from feast import FeatureStore


BASE_DIR = Path(__file__).resolve().parents[1]
FEATURE_REPO = BASE_DIR / "feature_repo"


def main() -> None:
    store = FeatureStore(repo_path=str(FEATURE_REPO))

    entity_df = pd.DataFrame(
        {
            "project_id": [6, 7, 9],
            "event_timestamp": pd.to_datetime(
                ["2026-01-01", "2026-01-01", "2026-01-01"], utc=True
            ),
        }
    )

    features = store.get_historical_features(
        entity_df=entity_df,
        features=[
            "project_features:project_text",
            "project_features:project_tag",
        ],
    ).to_df()

    print(features)


if __name__ == "__main__":
    main()