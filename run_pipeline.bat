@echo off
echo Running AIMLOps feature pipeline...

python src\ingest_data.py

cd feature_repo
feast apply
cd ..

python src\retrieve_historical_features.py
python src\materialize_features.py
python src\retrieve_online_features.py

echo Pipeline completed successfully.