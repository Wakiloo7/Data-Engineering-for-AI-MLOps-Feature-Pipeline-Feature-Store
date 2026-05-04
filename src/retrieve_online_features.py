from pathlib import Path
from feast import FeatureStore


BASE_DIR = Path(__file__).resolve().parents[1]
FEATURE_REPO = BASE_DIR / "feature_repo"


def main() -> None:
    store = FeatureStore(repo_path=str(FEATURE_REPO))

    result = store.get_online_features(
        features=[
            "project_features:project_text",
            "project_features:project_tag",
        ],
        entity_rows=[
            {"project_id": 6},
            {"project_id": 7},
        ],
    ).to_dict()

    print(result)


if __name__ == "__main__":
    main()