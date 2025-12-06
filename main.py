import hydra
from omegaconf import DictConfig
import pandas as pd
import polars as pl
import time
import os

@hydra.main(version_base=None, config_path="conf", config_name="config")
def main(cfg: DictConfig):
    
    print(f"[Start] Analysis for: {cfg.experiment.region_name}")
    print(f"Data Path: {cfg.data.file_path}")
    print("-" * 60)

    # 데이터 파일 확인
    if not os.path.exists(cfg.data.file_path):
        print(f"오류: '{cfg.data.file_path}' 파일이 없습니다.")
        return

    # === [Round 1] Pandas (느림) ===
    print(". Pandas 실행 중... (메모리 로딩)")
    start_pd = time.time()
    
    # 데이터 로드 & 필터링 & 연산
    df_pd = pd.read_csv(cfg.data.file_path)
    df_pd = df_pd[df_pd['passenger_count'] >= cfg.experiment.min_passengers]
    mean_pd = df_pd['trip_duration'].mean()
    
    time_pd = time.time() - start_pd
    print(f" 결과: {mean_pd:.2f}초")
    print(f" 소요 시간: {time_pd:.4f}초")
    print("-" * 60)

    # === [Round 2] Polars (빠름) ===
    print("2. Polars 실행 중... (Lazy Evaluation)")
    start_pl = time.time()

    # Lazy API 사용: scan_csv()로 계획만 세우고 collect()로 실행
    q = (
        pl.scan_csv(cfg.data.file_path)
        .filter(pl.col('passenger_count') >= cfg.experiment.min_passengers)
        .select(pl.col('trip_duration').mean())
    )
    result_pl = q.collect().item()
    
    time_pl = time.time() - start_pl
    print(f" 결과: {result_pl:.2f}초")
    print(f" 소요 시간: {time_pl:.4f}초")
    
    # === [최종 결론] ===
    print("=" * 60)
    if time_pl > 0:
        speedup = time_pd / time_pl
        print(f"결론: Polars가 Pandas보다 약 {speedup:.1f}배 빠릅니다!")
    else:
        print("결론: Polars가 너무 빨라서 측정 불가 수준입니다!")
    print("=" * 60)

if __name__ == "__main__":
    main()