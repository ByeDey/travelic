

# Travelic - 이미지 기반 여행지 추천 시스템

졸업작품 프로젝트 | 이미지를 업로드하면 유사한 여행지를 추천해주는 AI 기반 웹 애플리케이션입니다.

---

## 주요 기능

### 1. 유사 여행지 추천
- 사용자가 여행지 사진을 업로드하면 ResNet50 모델로 특징 벡터를 추출
- 코사인 유사도 계산을 통해 DB 내 가장 유사한 여행지 이미지 3장 추천
- 추천된 이미지 클릭 시 Google Maps에서 해당 위치 확인 가능

### 2. YOLO 랜드마크 탐지 (BETA)
- 커스텀 학습된 YOLOv8 모델로 이미지 내 랜드마크/여행지 특징 인식
- 탐지된 객체의 신뢰도(confidence)를 게이지 바로 시각화

### 3. 여행지 지도 연동
- `LandmarkDB.xml` 기반 위도/경도 메타데이터 조회
- 클릭 한 번으로 Google Maps에서 실제 위치 확인

---

## 기술 스택

| 분류 | 기술 |
|------|------|
| Backend | Python, Flask |
| ML / AI | YOLOv8 (Ultralytics), ResNet50, PyTorch |
| 이미지 처리 | Pillow, torchvision |
| 유사도 계산 | scikit-learn (cosine similarity) |
| 스토리지 | AWS S3 (boto3) |
| Frontend | HTML, CSS, JavaScript |

---

## 아키텍처

```
사용자 이미지 업로드
    │
    ├── [유사 추천] ResNet50 특징 추출 → 코사인 유사도 비교 → 상위 3개 추천
    │
    └── [YOLO 탐지] YOLOv8 예측 → 랜드마크 클래스 + 신뢰도 반환

추천 결과 → S3에서 Presigned URL로 이미지 제공 → 지도 연동
```

---

## 설치 및 실행

### 1. 저장소 클론
```bash
git clone https://github.com/ByeDey/travelic.git
cd travelic
```

### 2. 의존성 설치
```bash
pip install -r requirements.txt
```

### 3. 환경변수 설정
```bash
cp .env.example .env
```
`.env` 파일을 열어 실제 AWS 및 Google Maps 키를 입력하세요.

```env
AWS_ACCESS_KEY_ID=your_aws_access_key
AWS_SECRET_ACCESS_KEY=your_aws_secret_key
S3_BUCKET=your_bucket_name
GOOGLE_MAPS_API_KEY=your_google_maps_api_key
```

### 4. YOLO 모델 다운로드
커스텀 학습된 `best.pt` 파일을 프로젝트 루트에 배치하세요.
(파일 크기가 크므로 별도 제공)

### 5. 서버 실행
```bash
python final-version.py
```
브라우저에서 `http://localhost:5000` 접속

---

## AWS S3 버킷 구조

```
your-bucket/
├── uploaded/          # 사용자가 업로드한 이미지
├── features/          # 추출된 특징 벡터 (.npz)
├── npz_folder/        # DB 이미지의 특징 벡터
├── yolo_upload/       # YOLO 분석용 업로드 이미지
├── yolo_result/       # YOLO 결과 이미지
└── metadata/
    └── LandmarkDB.xml # 여행지 위도/경도 메타데이터
```

---

## 특징 벡터 사전 생성 (`feature.py`)

새로운 여행지 이미지를 DB에 추가할 때 사용합니다.

```bash
export IMAGE_FOLDER=./your_image_folder
python feature.py
```

생성된 `.npz` 파일을 S3의 `npz_folder/`에 업로드하면 추천 대상에 포함됩니다.

---

## 프로젝트 구조

```
travelic/
├── final-version.py         # Flask 메인 서버
├── feature.py               # 특징 벡터 사전 추출 스크립트
├── key.py                   # S3 객체 목록 조회 유틸리티
├── requirements.txt         # Python 의존성
├── .env.example             # 환경변수 템플릿
├── templates/
│   ├── index.html           # 메인 홈페이지
│   ├── recommend_similar_images.html  # 유사 여행지 추천 페이지
│   ├── YOLO.html            # YOLO 탐지 페이지
│   └── display_map.html     # 지도 표시 페이지
└── static/
    ├── css/                 # 스타일시트
    └── image/               # 정적 이미지 리소스
```