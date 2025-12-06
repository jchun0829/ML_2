import time
import pandas as pd
import polars as pl
import matplotlib.pyplot as plt
import os

# ==========================================
# 1. 설정 (파일 경로 및 계산 로직)
# ==========================================
DATA_PATH = 'data/train.csv'

def calculate_logic_pandas(df):
    """
    Pandas로 수행할 연산 로직을 여기에 적습니다.
    (예시: 'fare_amount' 컬럼의 평균 계산)
    """
    # 사용자의 실제 컬럼명에 맞춰 수정하세요. 
    # 여기서는 수치형 데이터의 전체 평균을 예시로 듭니다.
    return df.select_dtypes(include='number').mean().mean()

def calculate_logic_polars(lazy_df):
    """
    Polars로 수행할 연산 로직을 여기에 적습니다.
    """
    return (
        lazy_df.select(pl.col(pl.Float64, pl.Int64))
        .mean()
        .collect() # 여기서 연산 수행
        .to_pandas().values.mean()
    )

# ==========================================
# 2. 벤치마킹 함수 정의
# ==========================================
def run_benchmark():
    print(f"[Start] Analysis for: {DATA_PATH}")
    
    # --- Pandas 실행 ---
    print("------------------------------------------------------------")
    print("1. Pandas 실행 중... (메모리 로딩)")
    start_pd = time.time()
    
    df_pd = pd.read_csv(DATA_PATH)
    res_pd = calculate_logic_pandas(df_pd)
    
    end_pd = time.time()
    time_pd = end_pd - start_pd
    print(f"결과: {res_pd:.4f}")
    print(f"소요 시간: {time_pd:.4f}초")

    # --- Polars 실행 ---
    print("------------------------------------------------------------")
    print("2. Polars 실행 중... (Lazy Evaluation)")
    start_pl = time.time()
    
    df_pl = pl.scan_csv(DATA_PATH)
    res_pl = calculate_logic_polars(df_pl)
    
    end_pl = time.time()
    time_pl = end_pl - start_pl
    print(f"결과: {res_pl:.4f}")
    print(f"소요 시간: {time_pl:.4f}초")

    # --- 결론 출력 ---
    speedup = time_pd / time_pl
    print("============================================================")
    print(f"결론: Polars가 Pandas보다 약 {speedup:.1f}배 빠릅니다!")
    print("============================================================")

    return time_pd, time_pl, speedup

# ==========================================
# 3. 그래프 시각화 함수
# ==========================================
def plot_results(pd_time, pl_time, speedup):
    # 1. 저장할 폴더 및 파일명 설정
    save_dir = 'assets'   # 혹은 'output'
    save_filename = 'benchmark_result.png'
    save_path = os.path.join(save_dir, save_filename)

    # 2. 폴더가 없으면 자동으로 생성 (에러 방지)
    os.makedirs(save_dir, exist_ok=True)

    libraries = ['Pandas', 'Polars']
    times = [pd_time, pl_time]
    colors = ['#1f77b4', '#ff7f0e']

    plt.figure(figsize=(10, 6))
    bars = plt.bar(libraries, times, color=colors, width=0.5)

    plt.title('Benchmark: Pandas vs Polars Execution Time', fontsize=16, fontweight='bold')
    plt.ylabel('Time (Seconds)', fontsize=12)
    plt.grid(axis='y', linestyle='--', alpha=0.5)

    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2.0, height + (max(times)*0.02), 
                 f'{height:.4f}s', 
                 ha='center', va='bottom', fontsize=12, fontweight='bold')

    plt.annotate(f'{speedup:.1f}x Faster!', 
                 xy=(1, pl_time), 
                 xytext=(0.5, pd_time / 2),
                 arrowprops=dict(facecolor='red', shrink=0.05),
                 fontsize=14, color='red', fontweight='bold',
                 bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="red", lw=2))

    # 3. 설정한 경로(assets/benchmark_result.png)에 저장
    plt.savefig(save_path)
    print(f"\n[Graph] 결과 그래프가 '{save_path}'에 저장되었습니다.")
    
    # 4. 마무리
    plt.tight_layout()
    plt.show()

# ==========================================
# 4. 메인 실행
# ==========================================
if __name__ == "__main__":
    try:
        # 1. 벤치마크 실행하고 시간 받아오기
        t_pandas, t_polars, speedup_val = run_benchmark()
        
        # 2. 받아온 시간으로 그래프 그리기
        plot_results(t_pandas, t_polars, speedup_val)
        
    except FileNotFoundError:
        print(f"\n[Error] '{DATA_PATH}' 파일을 찾을 수 없습니다.")
        print("파일 경로가 올바른지 확인해주세요.")
    except Exception as e:
        print(f"\n[Error] 오류가 발생했습니다: {e}")