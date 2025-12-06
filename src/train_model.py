# train_model.py
import hydra
from omegaconf import DictConfig
import polars as pl
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
import time
import os

@hydra.main(version_base=None, config_path="../conf", config_name="config")
def main(cfg: DictConfig):
    print(f"🚀 [Experiment] Region: {cfg.experiment.region_name}")
    print(f"⚙️  Model Config: Trees={cfg.model.n_estimators}, Depth={cfg.model.max_depth}")
    print("-" * 60)

    # 1. Polars로 고속 전처리 (속도 활용)
    start_time = time.time()
    q = (
        pl.scan_csv(cfg.data.file_path)
        .filter(pl.col('passenger_count') >= cfg.experiment.min_passengers)
        .select(['passenger_count', 'pickup_longitude', 'pickup_latitude', 'trip_duration'])
        .drop_nulls()
    )
    df = q.collect()
    print(f"✅ Data Loaded: {df.height} rows ({time.time() - start_time:.2f}s)")

    # 2. 데이터 분할
    X = df.select(['passenger_count', 'pickup_longitude', 'pickup_latitude']).to_pandas()
    y = df.select('trip_duration').to_pandas()
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=cfg.model.test_size, random_state=42
    )

    # 3. 모델 학습 (Hydra로 파라미터 제어)
    print(f"🤖 Training RandomForest...")
    model = RandomForestRegressor(
        n_estimators=cfg.model.n_estimators, # Hydra 설정값
        max_depth=cfg.model.max_depth,       # Hydra 설정값
        n_jobs=-1
    )
    model.fit(X_train, y_train.values.ravel())

    # 4. 결과 출력
    score = model.score(X_test, y_test)
    print(f"📊 R² Score: {score:.4f}")
    print("=" * 60)

if __name__ == "__main__":
    main()