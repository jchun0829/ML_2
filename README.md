# foss-2025-2-final

## 이름 - 정원호
## 학번 - 202422125
## 주제 - Polars + Hydra를 활용한 고성능 데이터 분석 및 머신러닝 파이프라인 구축

# 동기

### 1. "Pandas는 너무 느리다" (Why Polars?)
데이터 사이언스 프로젝트를 진행하며 가장 큰 병목은 **데이터 로딩 속도**였습니다.
현업 표준인 `Pandas`조차 **150만 행(Row)**이 넘는 NYC 택시 데이터를 메모리에 올리는 데에만 3~4초가 소요되었고, 이는 빠른 실험 반복을 방해했습니다.
 **해결책:** Rust 기반의 초고속 라이브러리 **Polars**와 **Lazy Evaluation(지연 연산)**을 도입하여 속도 한계를 극복했습니다.

### 2. "실험 관리가 엉망이다" (Why Hydra?)
좋은 성능을 내기 위해 실험 조건을 바꿀 때마다, 코드를 직접 수정(Hard-coding)하고 파일을 복사(`final.py`, `real_final.py`)하는 비효율적인 방식이 반복되었습니다.
이로 인해 "어떤 파라미터가 최적이었는지" 기억하지 못하는 **재현성(Reproducibility) 문제**가 발생했습니다.
 **해결책:** 설정(Config)과 코드를 완벽하게 분리해 주는 **Hydra**를 도입하여, 코드 수정 없이 실험을 제어하도록 개선했습니다.

# 수행 내용

## 📊 사용 데이터셋 (Dataset)
* **데이터명:** NYC Taxi Trip Duration
* **데이터 크기:** 약 150만 행 (1.5M+ Rows)
* **선정 이유:** 대용량 시계열 데이터의 날짜 변환 및 필터링 연산을 통해 파이프라인의 **극한 성능(Stress Test)**을 증명하기 위함입니다.

<br>

## 🛠️ 기술 스택 (Tech Stack)
![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)
![Polars](https://img.shields.io/badge/Polars-Fast%20DataFrame-red)
![Hydra](https://img.shields.io/badge/Hydra-Config%20Management-orange)
![Scikit-Learn](https://img.shields.io/badge/Scikit_Learn-Machine%20Learning-yellow)

<br>

## 💡 주요 기능 (Key Features)

### ⚡ 1. 압도적인 속도 (Lazy Evaluation)
* `read_csv` 대신 Polars의 **`scan_csv`**를 사용하여 데이터를 즉시 읽지 않고 **실행 계획(Plan)**만 수립합니다.
* 이를 통해 메모리 사용량을 최소화하고 병렬 처리를 극대화했습니다.

### 🎛️ 2. 완벽한 실험 제어 (Hydra Configuration)
* 모든 파라미터는 `conf/config.yaml` 파일로 분리되어 있습니다.
* **Multi-run 지원:** 코드를 수정하지 않고 터미널 명령어 한 줄로 여러 실험을 동시에 수행합니다.

### 📂 3. 자동 로깅 시스템 (Auto Logging)
* 실행 시마다 `outputs/날짜/시간` 폴더가 자동 생성됩니다.
* 해당 실험에 사용된 **설정값(`config.yaml`)**과 **결과 로그(`main.log`)**가 박제되어 언제든 실험을 복원할 수 있습니다.

<br>

## 🗣️ 토의 (Discussion)

### 1. 성과 및 의의
* **메모리 효율성과 속도의 혁신:** 기존 Pandas는 'Eager Execution(즉시 실행)' 방식으로 인해 데이터 로딩 시 메모리 사용량이 급증했으나, **Polars의 'Lazy API'**를 도입함으로써 150만 건의 데이터도 메모리 오버헤드 없이 처리할 수 있었습니다. 벤치마크 결과 **약 20배 이상의 속도 향상**을 확인했습니다.
* **실험의 재현성 확보:** Hydra를 통해 코드와 설정(Config)을 분리함으로써, "어떤 파라미터로 학습했는지"를 완벽하게 추적할 수 있게 되었습니다. 특히 `multirun` 기능을 통해 단순 반복 작업(No-code change)으로 하이퍼파라미터 튜닝이 가능해져 연구 생산성이 크게 향상되었습니다.

### 2. 향후 발전 방향 (Future Work)
* **시각화 도구 연동:** 현재는 Hydra가 로그를 로컬 폴더(`outputs/`)에 저장하지만, 향후 **WandB(Weights & Biases)**나 **MLflow**와 연동하여 실험 결과를 웹 대시보드에서 실시간으로 시각화하는 기능을 추가할 예정입니다.
* **클라우드 확장:** 현재는 로컬 환경에서 실행되지만, Hydra의 플러그인을 활용하여 AWS나 Azure 같은 클라우드 환경으로 파이프라인을 배포하여 더 큰 규모의 데이터를 처리해보고자 합니다.
