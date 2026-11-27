<a id="top"></a>

<!-- 그림은 tools/make_assets.py로 만든다. 포트폴리오 사이트와 같은 디자인(무채색 바탕, 검정 글자, 라임은 어두운 면 위에만, Pretendard + Anton)이고, 그림 속 글자와 수치는 아래 본문과 같이 고친다. -->
<a href="https://seungyoon-portfolio.vercel.app"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/seung-oon/seung-oon/main/assets/hero-dark.svg"><img src="https://raw.githubusercontent.com/seung-oon/seung-oon/main/assets/hero-light.svg" width="100%" alt="추천 모델을 재현하고, 어디서 틀리는지 검증합니다 · 김승윤 · 한성대학교 컴퓨터공학부 4학년 · 한양대학교 BigDaS Lab 2027년 1학기 석사 입학 예정 · SafeDrug 재현 test Jaccard 0.508~0.515 (원 논문 0.511), 군집 간 격차 0.061"></picture></a>

MIMIC 기반 의약품 추천 모델의 재현성과 평가를 연구하고, 공간 DB와 그래프 탐색 기반 백엔드를 만듭니다.

**[포트폴리오](https://seungyoon-portfolio.vercel.app)** · **[연구 상세](https://seungyoon-portfolio.vercel.app/research.html)** · **[메일](mailto:rlatmddbs02@gmail.com)** · **[LinkedIn](https://www.linkedin.com/in/%EC%8A%B9%EC%9C%A4-%EA%B9%80-87099041a/)**

### 실험 기록

<p><a href="https://github.com/seung-oon/drug-recommendation-research"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/seung-oon/seung-oon/main/assets/check-cluster-dark.svg"><img src="https://raw.githubusercontent.com/seung-oon/seung-oon/main/assets/check-cluster-light.svg" width="100%" alt="군집 격차의 원인이 방문 표현 부족이라는 가설: 전체 Jaccard 0.508 → 0.518, 군집 간 격차 0.061은 그대로"></picture></a>
<a href="https://github.com/KozzilzzilE/DCC_Problem"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/seung-oon/seung-oon/main/assets/check-dcc-dark.svg"><img src="https://raw.githubusercontent.com/seung-oon/seung-oon/main/assets/check-dcc-light.svg" width="100%" alt="DCC 드문 증상 F1 개선: Macro F1@0.5 0.5967 → 0.6496, 최종 제출 0.6599"></picture></a>
<a href="https://github.com/seung-oon/drug-recommendation-research"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/seung-oon/seung-oon/main/assets/check-ddi-dark.svg"><img src="https://raw.githubusercontent.com/seung-oon/seung-oon/main/assets/check-ddi-light.svg" width="100%" alt="SafeDrug DDI 페널티의 군집별 영향: 군집 간 초과 DDI 격차 0.030 → 0.016, 4시드"></picture></a></p>

## Research

**[의약품 추천 모델 재현성 연구](https://github.com/seung-oon/drug-recommendation-research)** · 2026 – 진행 중 · 독립연구

- MIMIC-III/IV에서 SafeDrug, GAMENet, MICRON, HI-DR을 재현하는 7개 트랙
- SafeDrug 재현: test Jaccard 0.508~0.515 (시드 0~3), 원 논문 0.511
- 진단 텍스트로 방문을 군집화했을 때 군집 간 Jaccard 격차 0.061 (보정 후, 풀링 기준, p 0.003)
- DDI 페널티를 끄면 군집 간 초과 DDI 격차 0.030 → 0.016 (k=10, 4시드)

## Competition

**[DCC 2026 · 119 신고 전화 AI](https://github.com/KozzilzzilE/DCC_Problem)** · 5인 팀 · 대학부 본선 진출

- 신고자 성별 분류를 혼자 구현: Wav2Vec2-base, Validation 통화 정확도 0.9835 (3,640통화)
- 증상 다중 라벨 분류: Macro F1@0.5 0.5967 → 0.6496 (pos_weight power 0.5), 최종 제출 앙상블 Validation 0.6599

## Engineering

| 프로젝트 | 한 일 | 스택 |
| --- | --- | --- |
| [Runify](https://github.com/KozzilzzilE/Running-Sketch-Server) | 그린 도형을 강남·서초 도보망 위 러닝 코스로 바꾸는 코스 생성 서버 전담 | Spring Boot · Kafka · PostGIS · pgRouting |
| [Safe-walk](https://github.com/safe-waalk/BE) | CCTV·보안등·안심벨 반경 집계로 보행 안전점수를 내는 API · Team Lead | Spring Boot · PostgreSQL · PostGIS |
| [Wayvi (ReelTrip)](https://github.com/Reeltrip/Backend) | 여행 링크를 Gemini로 분석해 요약카드와 여행계획으로 만드는 서비스의 추출·카드·계획·공유 API | Java 21 · Spring Boot 3 · MySQL · Gemini API |
| [ShiftRhythm](https://github.com/2026-1-midtone/Backend) | 근무표 사진을 OCR로 읽어 일정을 채우는 교대근무 리듬 코칭 앱 백엔드 | Google Document AI · MySQL · Redis |
| [OnRoot AI](https://github.com/On-root-AI/BE) | Q-Net 시험 일정으로 학습 계획을 만드는 자격증 플래너 백엔드 | Gemini API · Spring Data JPA · MySQL |

## Tech

- **AI · ML**: Python, PyTorch, Transformers, Wav2Vec2, LangChain, RAG
- **Backend**: Java, Spring Boot, PostgreSQL, PostGIS, pgRouting, MySQL, Redis, Kafka
- **Infra**: AWS, GCP, Docker, GitHub Actions

<a href="https://seungyoon-portfolio.vercel.app"><img src="https://raw.githubusercontent.com/seung-oon/seung-oon/main/assets/footer.svg" width="100%" alt="Seungyoon Kim · seungyoon-portfolio.vercel.app"></a>
