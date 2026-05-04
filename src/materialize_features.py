from datetime import datetime, timezone
from pathlib import Path

from feast import FeatureStore


BASE_DIR = Path(__file__).resolve().parents[1]
FEATURE_REPO = BASE_DIR / "feature_repo"


def main() -> None:
    store = FeatureStore(repo_path=str(FEATURE_REPO))
    store.materialize_incremental(end_date=datetime.now(timezone.utc))
    print("Materialized latest project features into the online store.")


if __name__ == "__main__":
    main()