from datetime import timedelta
from pathlib import Path

from feast import Entity, FeatureView, Field, FileSource, ValueType
from feast.types import String


BASE_DIR = Path(__file__).resolve().parents[1]
FEATURE_FILE = BASE_DIR / "data" / "processed" / "project_features.parquet"


project = Entity(
    name="project_id",
    join_keys=["project_id"],
    value_type=ValueType.INT64,
    description="Unique project identifier",
)

project_features_source = FileSource(
    name="project_features_source",
    path=str(FEATURE_FILE),
    timestamp_field="event_timestamp",
)

project_features_view = FeatureView(
    name="project_features",
    entities=[project],
    ttl=timedelta(days=3650),
    schema=[
        Field(name="project_text", dtype=String),
        Field(name="project_tag", dtype=String),
    ],
    source=project_features_source,
    online=True,
)