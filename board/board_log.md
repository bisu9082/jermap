# jermap — EDITOR BOARD 재소집 (R2, 주제 B′) · 2026-11-28

> 6인(E1·E2·E3·R1·R2·R3)이 건별로 독립 판정 → 6인 디스커션 → 합의 1개.
> 판정 기준: 통과 / 보완 / 중단. 낙관 편향 금지(JCCM 데스크 리젝 이후 원칙).

---

## 0. 이번 라운드에 새로 확인한 사실 (판정 입력값)

| # | 확인 항목 | 결과 | 출처 |
|---|---|---|---|
| F1 | JER 리뷰 요건 | **"Review papers must present novel interpretation of previously published literature."** 가설을 세우고 인용 문헌으로 검증하는 형식을 이상형으로 제시 | JER Guide for Authors (ScienceDirect) |
| F2 | unsolicited review / 사전문의 | 명시 없음. 초청은 virtual special issue 한정, 그 외는 일반 투고. **사전문의 요건 없음** | 같은 문서 |
| F3 | 형식 | 초록 ≤250단어, 키워드 1–7, Highlights 3–5개(각 ≤85자) 필수, 그래픽초록 권장, AI 공시는 참고문헌 앞 별도 절, data statement 필수(Option C) | 같은 문서 |
| F4 | 편집진 | EiC Steve Sheppard(ECOMatters, 방사생태). AE 중 **Eric Petermann(BfS) — 라돈·예측모델·공간분석·매핑·ML**, **Sheldon Landsberger(UT Austin)** | JER editorial board 페이지 |
| F5 | 2025 자체감쇠 리뷰 | Almaz & Landsberger, "Self-attenuation in gamma-ray spectrometry: theory, correction methods, and applications" (JER). 저자 중 1인이 **현 AE**. 별도로 Barba-Lobo 2025 critical review(Radiat Phys Chem 232:112665)도 있음 | 기관 리포지터리 메타데이터 |
| F6 | **radmap의 정체** | radmap은 독립 벤치마크가 아니라 **J39(JER 300:108185, 원고번호 JENVRAD-D-26-00618)의 재현 저장소**다 | radmap/README.md, CITATION.cff |
| F7 | radmap 교차검증 | **random 5-fold와 spatial block 5-fold 둘 다 있다.** spatial block은 x축 방향 연속 띠 5개(`spatial_block_folds`), 2-D 블록 함수(`blocks_2d`)는 있으나 기본값 아님 | src/radmap/cross_validation.py, config/params.yaml |
| F8 | radmap 재현성 | 합성 벤치마크 보관본(`synth_anisotropy_CV.csv`)과 재현본(`..._reproduced.csv`)이 **정량은 물론 정성 패턴도 일부 불일치**. 예: spatial OK R=2/5/10/20 → 보관 0.858/0.847/0.574/−0.566 (단조 감소) vs 재현 0.417/0.333/0.193/0.396 (단조 아님). spatial IDW R=20 → 보관 −15.34 vs 재현 0.159 | results/*.csv |
| F9 | radmap 설계 | 합성 벤치마크에서 Aniso_OK에 **참값 R을 오라클로 주입**하고 variogram 모수를 고정(폴드 내 재추정 아님). 후쿠시마·HotSpot 사례 스크립트는 저장소에 없음 | src/radmap/synthetic_benchmark.py |
| F10 | J39 실데이터 random vs spatial CV | 후쿠시마 2020 IDW 0.903→0.533, OK 0.955→0.747 / 2011 IDW 0.882→0.638 | results/spatial_blockCV_summary.md |
| F11 | `radiation_measurements` (JRP-104246) | **Provisionally Accepted**(2026-11), 저작권 양식 미완. under review는 아님. DOI 미발급 | 메모리 |
| F12 | 과거 #36~#38 초안 | 과거 대화 검색에서 미발견. 볼트 레포 연결은 이번 세션에서 권한 거부로 못 봄 | — |

※ 재현 스크립트 실행은 이 세션 환경에서 차단돼 직접 재실행하지 못했다. F8은 저장소에 커밋된 두 산출물 비교다.

---

## 1. 건별 독립 판정

### 건 1 — 스코프·주어 (B′: ¹³⁷Cs 침적장 추정, 보간은 보정층)

| | 판정 | 근거 |
|---|---|---|
| E1 | 보완 | 주어 전환은 맞다. 그러나 F1 기준으로 B′는 아직 "보정층 목록"이지 **해석(가설)**이 없다. 목록 리뷰는 데스크에서 끊긴다 |
| E2 | 통과 | F4 — 매핑·공간분석 AE가 있다. "지오통계 리뷰어 풀이 얇다"던 R1 판단은 철회 |
| E3 | 보완 | 주어는 통과. 다만 Landsberger가 AE이고 자체감쇠 리뷰 저자다. 층 1을 그 리뷰 요약으로 채우면 핸들링 에디터 눈앞에서 중복이 된다 |
| R1 | 보완 | 핵종이 주어라면 침적 후 이동(재부유·침투·식생)이 별도 층이어야 한다. 현재 6층에 없다 |
| R2 | 통과 | 층 1·2 배치(기하·자체감쇠 → 검출기 응답·footprint)는 측정 쪽에서 보면 올바른 순서다 |
| R3 | 보완 | "보정층" 프레임은 좋다. 그런데 검증 설계(CV)는 보정층이 아니라 **보고 층**이다. 층 순서에서 분리해야 한다 |

### 건 2 — Original contribution (radmap 벤치마크)

| | 판정 | 근거 |
|---|---|---|
| E1 | 중단 | F6 — J39 결과를 리뷰의 "새 기여"로 넣으면 리뷰가 J39 재게재가 된다 |
| E2 | 중단 | 심사자는 J39를 바로 찾는다. 같은 저널 같은 권호다 |
| E3 | **중단(거부권급)** | redundant publication. 게다가 F8 때문에 합성 벤치마크 수치는 재현이 안 된다. 리뷰 본문에 한 자리도 넣으면 안 된다 |
| R1 | 중단 | 동의 |
| R2 | 보완 | 대체 기여가 있어야 리뷰가 선다. 빼기만 하면 F1을 못 넘는다 |
| R3 | 중단 | F9 — 오라클 R 주입이면 Aniso_OK 우위는 설계에서 나온 값이다. 리뷰가 "벤치마크 우위"를 주장하는 근거로 못 쓴다 |

### 건 3 — radmap 교차검증·재현성 (R3 최우선 항목)

| | 판정 | 근거 |
|---|---|---|
| E1 | 보완 | 리뷰 범위 밖이지만 J39 신뢰와 연결된다 |
| E2 | 보완 | spatial block CV는 있다(F7). R3의 원래 질문은 해소 |
| E3 | 보완 | F8은 J39 저장소 문제다. 리뷰와 별개로 README의 "Figure 7 정성 패턴 재현" 문구를 고치거나 저장소를 바로잡아야 한다. 리뷰 투고 전에 정리 권고 |
| R1 | 보완 | 동의 |
| R2 | 보완 | 동의 |
| R3 | 보완 | 질문은 해소됐다(spatial CV 있음). 단 1-D 띠 블록은 하류 방향 절단이라 이방성장에서 외삽 강도가 방향마다 다르다. 리뷰에서 J39 수치를 인용할 때 이 한계를 명시 |

### 건 4 — 불확도 floor (JRP-104246) 인용

| | 판정 | 근거 |
|---|---|---|
| E1 | 통과 | 서베이미터 floor는 층 2(검출기 응답)의 사례로 쓰면 스코프 안 |
| E2 | 보완 | DOI 나오기 전에는 "in press"도 DOI 확인 원칙 위반 |
| E3 | 보완 | F11 — 심사중 아님, 금지 사유 해소. **DOI 발급 후에만 인용.** 그 전에 리뷰를 내면 숫자 빼고 정성 서술 |
| R1 | 통과 | — |
| R2 | 보완 | 34.34%/12.74%는 선량률 floor다. ¹³⁷Cs 침적량(kBq m⁻²)으로 가는 변환 불확도와 섞으면 안 된다. 단위 경로 명시 |
| R3 | 통과 | — |

### 건 5 — 자기인용 구성

| | 판정 | 근거 |
|---|---|---|
| E1 | 통과 | 5편 이하면 문제 없음 |
| E2 | 통과 | — |
| E3 | 보완 | HANDOVER는 4편(J39·J50·J62·J38)이라 했지만 층 2에 J61을 쓰므로 실제 **5편**. J39·J50 동일 권호 2편은 사례자료로만, "as shown by" 류 권위 인용 금지 |
| R1 | 통과 | — |
| R2 | 통과 | J61은 footprint 층의 실측 근거로 정당 |
| R3 | 통과 | — |

### 건 6 — 선행 리뷰와의 차별화 (자체감쇠 2편, SIC2004)

| | 판정 | 근거 |
|---|---|---|
| E1 | 보완 | 차별화 1단락이 아직 없다 |
| E2 | 보완 | SIC2004 공격(“20년 전 비교 반복”)에 대한 답이 F1식 가설이어야 한다 |
| E3 | 보완 | F5 — 자체감쇠 리뷰는 **2편**(JER + RPC). 둘 다 인용하고 층 1은 짧게 위임 |
| R1 | 보완 | — |
| R2 | 통과 | 자체감쇠 리뷰는 시료 내부 보정, B′는 그 보정이 지도 단계까지 어떻게 전파·누락되는가. 차별점은 분명하다 |
| R3 | 보완 | SIC2004는 알고리즘 정확도 비교였다. 이 리뷰는 "정확도 보고가 무엇을 빠뜨리나"로 질문이 다르다는 걸 서론에 박아야 한다 |

### 건 7 — 사전문의(inquiry) 여부·수신자

| | 판정 | 근거 |
|---|---|---|
| E1 | 보완 | F2 — 요건이 없다. 보내도 되지만 데스크 판단은 원고로 한다 |
| E2 | 통과 | 짧은 문의는 비용이 낮고, 스코프를 미리 확인할 수 있다. 수신자는 EiC |
| E3 | 통과 | 발송은 Ku 승인 후(절대 규칙 5) |
| R1·R2·R3 | 기권 | 운영 사항 |

### 건 8 — 사례 묶음·군/비상 제외

| | 판정 | 근거 |
|---|---|---|
| 6인 전원 | 통과 | 체르노빌·후쿠시마·해양방출 유지, 군·비상은 전망 1단락(J38) |

---

## 2. 6인 디스커션 (요지)

- **E1:** 건 2가 무너지면 건 1의 내 보완 요구(가설 부재)와 같은 구멍이 된다. 새 기여는 F1이 직접 말해 준다 — 문헌으로 검증하는 가설.
- **R3:** 가설 후보가 있다. *"출판된 ¹³⁷Cs 침적 지도는 보간 단계의 오차만 보고하고, 실제 오차 예산을 지배하는 상류 보정층과 검증 설계는 보고하지 않는다. 그래서 보고된 지도 불확도는 과소평가돼 있다."* J39의 random→spatial 하락(F10)이 그 가설의 한 실례다.
- **R2:** 그 가설은 측정 쪽에서 말이 된다. 층 1·2가 비보고되면 점값 자체가 흔들리는데 지도는 그 위에 앉아 있다.
- **R1:** 그럼 층에 "침적 후 재분배"를 넣어 달라. 시간 정규화가 물리적 감쇠만 하는지, 이동까지 하는지를 코딩 항목으로.
- **E3:** 검증 방법이 문헌 코딩이면 radmap 문제는 리뷰에서 빠진다. J39는 사례 하나로만, 수치는 J39 게재본 본문에서만 옮긴다. 저장소 수치는 쓰지 않는다.
- **E2:** 코딩 대상 규모가 관건이다. 40편 미만이면 "선별 사례"로 읽힌다. 체르노빌·후쿠시마·해양방출에서 ¹³⁷Cs 공간 재구성 논문을 체계 검색으로 모아야 한다.
- **E1:** 그 구조면 내 세 기준(핵종 주어 / 정량 보정 환원 / 실사건 귀속)을 다 넘는다. 거부권 행사 안 한다.
- **R3:** CV는 층이 아니라 별도 축으로. "보정층 × 보고 여부" 행렬과 "검증 설계" 열을 분리.

---

## 3. 합의 (1개 방향)

```
🏛 EDITOR BOARD R2 — 주제 B′ · Journal of Environmental Radioactivity
  E1 스코프 : 통과(조건부) · 주어 핵종 OK. 단 가설 검증형으로 재구성할 것
  E2 심사   : 통과 · 매핑 AE 존재로 배정 리스크 해소
  E3 무결성 : 보완 · radmap 수치 전면 제외, J39는 게재본 수치만, JRP는 DOI 후
  R1 이적   : 보완 · '침적 후 재분배' 층 추가
  R2 분광   : 통과 · 자체감쇠 리뷰 2편에 층 1 위임
  R3 통계   : 통과 · CV 질문 해소, 검증 설계는 별도 축으로
  ─────────────────────────
  합의 : B′ 유지 + 기여를 'radmap 벤치마크' → '¹³⁷Cs 지도 문헌 보정층 감사'로 교체
  소수 : E3 — J39 저장소 재현 불일치(F8)는 리뷰와 별개로 먼저 정리
```

### 확정 골격 (B″)

**가제:** *What ¹³⁷Cs deposition maps leave out: a correction-layer audit of published reconstructions after Chernobyl, Fukushima and marine releases*

**가설 (F1 요건):** 출판된 ¹³⁷Cs 침적 지도는 보간 단계의 정확도만 보고하고, 오차 예산을 지배하는 상류 보정과 검증 설계는 보고하지 않는다. 따라서 보고된 지도 불확도는 체계적으로 과소평가돼 있다.

**검증 방법 (original contribution):** 체계 검색으로 모은 ¹³⁷Cs 공간 재구성 논문 n ≥ 40편을 아래 7층 × 보고 여부 + 검증 설계 축으로 전수 코딩

| 층 | 내용 | 대표 근거 |
|---|---|---|
| L1 | 시료 기하·자체감쇠 | Almaz & Landsberger 2025, Barba-Lobo 2025에 위임 (짧게) · J50 |
| L2 | 검출기 응답·footprint·입체각 | J61 · (JRP floor는 DOI 후) |
| L3 | 고도·지면 기하 보정 | J39 AGCF |
| L4 | 시간 정규화 (물리 감쇠) | J39 |
| L5 | 침적 후 재분배 (재부유·침투·식생) | R1 요구 — 신설 |
| L6 | 공간 보간 | SIC2004 등 |
| L7 | 적응적 재표본 | J62 |
| 축 V | 검증 설계 (none / random CV / spatial CV / 독립 검증셋) | J39 random→spatial 하락은 실례 1건 |
| 축 U | 불확도 전파 보고 여부 | — |

**자기인용 5편:** J39 · J50 · J61 · J62 · J38(전망). JRP는 DOI 발급 시 6편.

---

## 4. 다음 할 일 (갱신)

- [x] radmap CV 설계 확인 → spatial block CV 있음 (질문 해소)
- [x] JER Guide for Authors 확인 → novel interpretation 요건, 사전문의 요건 없음
- [x] 편집진 확인 → EiC Sheppard, 매핑 AE Petermann, 자체감쇠 리뷰 저자 Landsberger(AE)
- [x] JRP 상태 → Provisionally Accepted, DOI 대기
- [ ] **[Ku 판단] J39 저장소 재현 불일치(F8·F9) 처리** — README 문구 수정 / 스크립트 정정 / 그대로 둠
- [ ] **[Ku 승인] EiC 대상 사전문의 발송 여부** (요건 아님, 선택)
- [ ] Step 3: 코딩 프로토콜(7층 + V/U 축) 확정 → 6인 건별 판정
- [ ] Step 3: 체계 검색 (OpenAlex/Crossref 우선, Scopus는 한양대 경유) → 후보 코퍼스
- [ ] 과거 #36~#38 초안 — 볼트 레포 접근 권한 필요
- [ ] 2025 자체감쇠 리뷰 2편 전문 확보 → 차별화 1단락

---
---

# R2.1 — J39 게재본 반영 최신화 · 2026-11-28

> 입력: `my paper/20261019 A spatiotemporally corrected radiological contamination mapping platform.pdf`
> (JER 300:108185, doi:10.1016/j.jenvrad.2026.108185, 접수 2026-07-16 · 수정 2026-09-24 · 게재승인 2026-10-04 · 온라인 2026-10-19)
> 게재본에서 Dataset link로 radmap 저장소를 명시하고 있다.

## 새로 확인한 사실

| # | 내용 | 위치 |
|---|---|---|
| G1 | **AGCF(고도 보정)·시간 정규화 모듈은 실증 검증하지 않았다.** 초록에서 "architecture components whose empirical validation is identified as future work"라고 밝힘 | 초록, §3 |
| G2 | Table 5(random vs spatial block CV)는 저장소 `spatial_blockCV_summary.md`와 **일치**한다. HotSpot Aniso_OK 0.79→0.74, TPS 0.77→0.78 / 후쿠시마 2020 IDW 0.90→0.53, OK 0.96→0.75, Aniso_OK 0.94→0.72, TPS 0.97→0.70 | Table 5 |
| G3 | §5.4 본문: spatial CV에서 **variogram·이방성·TPS 평활을 폴드마다 학습 구간으로 재추정**했고, 이방성은 방향 variogram으로 데이터에서 회수했다("no reference-field information")고 서술 | §5.4 |
| G4 | 그런데 저장소의 Fig. 7 재현 코드(`synthetic_benchmark.py`)는 **참값 R을 주입하고 variogram을 고정**한다. G3와 다르다 | 저장소 |
| G5 | 게재본 Fig. 7은 "isotropic OK degrades monotonically"라고 썼다. 이 주장은 저장소 **보관본** CSV(0.858→0.847→0.574→−0.566)와는 맞지만, 저장소 **스크립트 출력**(0.417/0.333/0.193/0.396)과는 맞지 않는다 | Fig. 7, results/*.csv |
| G6 | 후쿠시마 사례는 **¹³⁷Cs 침적량(kBq m⁻²)이 아니라 공간선량률** 재구성이다 | §4 |
| G7 | 자기인용 후보 추가: **Bae, Lee, Lee, Byun, Kang (2025) JER 288:107725** — 한국 15개 지점 Be-7·K-40 침적의 기상·지질 요인. 기존 13편 목록에 없다 | `my paper/20250101 Environmental drivers of Be-7...pdf` |

## 변경된 건만 6인 재판정

### 건 3′ — J39 게재본 ↔ 저장소 불일치 (G3·G4·G5)

| | 판정 | 근거 |
|---|---|---|
| E1 | 보완 | 리뷰 스코프와는 무관하다. 그러나 리뷰에서 J39를 인용하면 심사자가 Dataset link를 누른다 |
| E2 | 보완 | 리뷰 심사 전에 정리돼 있어야 한다 |
| E3 | **중단(리뷰 투고 차단 조건)** | 게재 논문에 적힌 방법(G3)과 공개 코드(G4)가 다르고, 공개 코드로는 Fig. 7의 정성 주장(G5)이 재현되지 않는다. 실제로 Fig. 7을 만든 코드가 로컬에 있으면 저장소에 올려 맞춘다. 없거나 그 코드로도 재현이 안 되면 corrigendum을 검토해야 한다. **리뷰 투고는 이 정리 뒤로** |
| R1 | 보완 | 동의 |
| R2 | 보완 | 동의 |
| R3 | 보완 | Table 5(실데이터)는 저장소 요약과 맞으니 리뷰 인용에는 문제없다. 문제는 합성 벤치마크(Fig. 7) 하나다 |

### 건 9 (신규) — J39를 보정층 L3·L4의 근거로 쓸 수 있나 (G1)

| | 판정 | 근거 |
|---|---|---|
| E1 | 보완 | L3·L4의 효과 근거로는 못 쓴다 |
| E2 | 통과 | 오히려 가설의 사례가 된다. "보정층을 정식화해도 실증 검증은 남는다"의 자기 사례 |
| E3 | 통과 | 자기 논문의 한계를 스스로 사례로 드는 건 self-promotion 반대 방향이다. 권장 |
| R1 | 통과 | — |
| R2 | 통과 | — |
| R3 | 통과 | — |

### 건 10 (신규) — 주어 단위: ¹³⁷Cs 침적량 vs 공간선량률 (G6)

| | 판정 | 근거 |
|---|---|---|
| E1 | 보완 | 주어가 핵종이면 침적량과 그 침적량이 만드는 선량률을 둘 다 포함해도 된다. 후쿠시마 중장기 선량률은 방사성 세슘이 지배한다 |
| E2 | 통과 | 실제 문헌도 항공 선량률 지도가 침적량 지도보다 많다. 둘을 다 넣어야 코퍼스 40편이 찬다 |
| E3 | 통과 | — |
| R1 | 통과 | — |
| R2 | **보완** | 선량률→침적량 변환(깊이 분포·이완질량깊이 가정, 환산계수)을 **독립 보정층**으로 둘 것. 이걸 안 하면 두 종류 지도를 같은 축에서 코딩할 수 없다 |
| R3 | 통과 | — |

### 건 5′ — 자기인용 (G7 추가)

| | 판정 | 근거 |
|---|---|---|
| E1 | 통과 | Be-7 침적의 기상 요인은 L5(침적 후 재분배·대기 침적 구동요인)의 국내 근거다 |
| E2 | 통과 | — |
| E3 | 보완 | 6편 중 JER이 3편(288, 300, 300)이 된다. 권호가 분산돼서 오히려 낫다. 단 Be-7은 자연 핵종이니 L5 서술에서 ¹³⁷Cs와의 유비를 명시해야 끼워넣기로 안 읽힌다 |
| R1 | 통과 | 대기 침적 구동요인 데이터는 L5에서 쓸모가 있다 |
| R2 | 통과 | — |
| R3 | 통과 | 15개 지점 공간분석은 V축(검증 설계) 코딩 사례로도 쓸 수 있다 |

## 6인 디스커션 (요지)

- **E3:** 건 3′는 리뷰 문제가 아니라 J39 문제다. 하지만 리뷰가 J39를 인용하고, J39는 radmap을 가리킨다. 정리 순서를 바꿀 수 없다.
- **R3:** 리뷰에서 쓸 J39 숫자는 Table 5뿐이다. Fig. 7은 인용하지 않는다. 그러면 리뷰 원고 작성은 병행 가능하고, 막히는 건 투고 시점뿐이다.
- **E1:** 동의. 작성은 진행, 투고 게이트에 건 3′를 건다.
- **R2:** 변환층을 L2와 L3 사이에 넣자. 측정 → 검출기 응답 → **선량률↔침적량 변환** → 고도 보정 순이다.
- **E2:** G1을 서론 동기 단락에 써도 된다. 저자 자신의 플랫폼 논문도 L3·L4 실증을 미뤘다는 건 리뷰 가설의 정직한 출발점이다.

## 합의 (R2.1)

```
🏛 EDITOR BOARD R2.1 — J39 게재본 반영
  합의 : B″ 유지. 원고 작성은 진행한다
  변경 ① 주어 확장 — ¹³⁷Cs 침적량 + 그것이 만드는 공간선량률
  변경 ② 보정층 L2b 신설 — 선량률↔침적량 변환 (R2)
  변경 ③ J39는 Table 5(random→spatial 하락)와 G1(L3·L4 미실증)로만 인용, Fig. 7 인용 금지
  변경 ④ 자기인용 6편 — Bae et al. 2025 (JER 288:107725) 추가, L5에 배치
  투고 게이트 : J39 저장소의 Fig. 7 재현 코드 정리 (E3 차단 조건)
```

### 보정층 (R2.1 확정)

| 층 | 내용 | 근거 |
|---|---|---|
| L1 | 시료 기하·자체감쇠 | Almaz & Landsberger 2025 · Barba-Lobo 2025에 위임 · J50 |
| L2 | 검출기 응답·footprint·입체각 | J61 · (JRP는 DOI 후) |
| **L2b** | **선량률↔침적량 변환 (깊이 분포·이완질량깊이·환산계수)** | 신설 (R2) |
| L3 | 고도·지면 기하 보정 | J39 AGCF — 정식화만, 실증은 미완(G1) |
| L4 | 시간 정규화 (물리 감쇠) | J39 — 동일(G1) |
| L5 | 침적 구동요인·침적 후 재분배 | Bae et al. 2025 · (R1) |
| L6 | 공간 보간 | SIC2004 등 |
| L7 | 적응적 재표본 | J62 |
| 축 V | 검증 설계 | J39 Table 5 |
| 축 U | 불확도 전파 보고 | — |

**자기인용 6편:** J39 · J50 · J61 · J62 · J38(전망) · Bae et al. 2025. JRP가 DOI를 받으면 7편.

## 다음 할 일 (R2.1 갱신)

- [ ] **[Ku] J39 Fig. 7 생성 코드 확인** — 로컬에 실제로 쓴 코드가 있으면 radmap에 올리고, 오라클 R과 고정 variogram이 들어간 현 스크립트를 교체. 없으면 corrigendum 검토
- [ ] `ku_publications.json`에 Bae et al. 2025 (JER 288:107725, doi:10.1016/j.jenvrad.2025.107725) 반영 여부 확인
- [ ] Step 3: 코딩 프로토콜(L1–L7 + L2b, V·U 축) 확정 → 6인 건별 판정
- [ ] Step 3: 체계 검색 (¹³⁷Cs 침적량 + 공간선량률 지도, 체르노빌·후쿠시마·해양방출)
- [ ] [Ku 승인] 편집장 사전문의 여부 (선택)

---
---

# R3 — 스토리 재설계: 저널이 원하는 이야기에서 출발 · 2026-11-28

> Ku 지시: 본인 논문을 축으로 삼지 말고, JER이 관심을 갖고 승인할 스토리를 짤 것.

## 입력 데이터 (OpenAlex S76547072, 2026-11-28)

**JER 리뷰 2021~ (96편) 피인용 상위에서 보이는 패턴**

| 패턴 | 예 (연도, 피인용) |
|---|---|
| 사고 간·생태계 간 **과정 종합** | Ten years of Fukushima radionuclides in environmental compartments (2022, 27) · Radionuclide resuspension across ecosystems (2021, 18) · Forest dynamics, Chernobyl & Fukushima (2025, 11) |
| **방법 비교 + 성능시험 + 가이드라인** | ²¹⁰Pb-dating models CFCS/CRS/PLUM/χ-mapping: review, performance tests, guidelines (2023, 39) |
| **메타분석 + 데이터 공백** | Radiocaesium soil-to-plant transfer meta-analysis, data gaps (2025) |
| 라돈 | groundwater radon (2022, 48) · earthquake precursor radon (2023, 46) · citizen science radon (2021, 37) |

**JER 매핑 논문 2021~ (제목 검색 45편)**
- 최다 피인용: *A new approach to assessing and mapping geogenic radon hazard* (2025, **230회**). 매핑에서 압도적 1위가 라돈이다
- 라돈 위험지도 Lorenz/Gini (2021) · 예측지도의 라돈 위험 과대추정 (2025) · 독일 실외 라돈 노출 지도 (2024)
- 사고 쪽: 후쿠시마 80 km 통합 공기선량률 지도 (2024, 정정공고 있음) · UAV/백팩 감마 업스케일링 (2024) · 체르노빌 항공감마 (2026)
- 배경 감마: 스위스 베이지안 (2021) · 벨기에 조화·지도화 (2022) · 인도 (2023) · 시드니 (2026)

**JER 밖에 이미 있는 리뷰 (중복 회피)**
- 라돈 우선지역(RPA) 통계방법 체계적 리뷰 — Rey et al. 2024, Front Public Health
- RPA 정의·추정·불확도 — Bossew 2018 · MetroRADON 매핑법 비교연습
- 후쿠시마 측정·지도화 방법 리뷰 — JAEA 계열 (10년 시점)
- 항공 방사선 매핑 개관 — Bristol 계열

→ **라돈만 다루는 매핑 리뷰나 후쿠시마만 다루는 매핑 리뷰는 이미 있다.** 비어 있는 것은 두 공동체를 **맞대어** 비교한 리뷰다.

## 후보 스토리 3개

| | 스토리 | 한 줄 |
|---|---|---|
| **A** | B″ ¹³⁷Cs 보정층 감사 (기존안) | 사고 지도는 상류 보정과 검증 설계를 보고하지 않는다 |
| **B** | **추정이냐 분류냐 — 라돈·배경감마·사고 ¹³⁷Cs 매핑 교차 리뷰** | 사고 지도는 임계값 결정(귀환·제염·구역)에 쓰이면서 연속 추정기로 평가된다. 라돈 매핑은 법정 기준(EU BSS)에 맞춰 이 문제를 이미 분류 문제로 풀었다 |
| **C** | 체르노빌 40년·후쿠시마 15년 매핑 교훈 | 사건 기념형 서사 |

## 6인 독립 판정 (/10)

| | A | B | C | 핵심 근거 |
|---|---|---|---|---|
| **E1** 스코프 | 6 · 보완 | **8 · 통과** | 5 · 보완 | A는 방법론 냄새가 남는다. B는 상위 두 클러스터(오염·이적 319, 라돈·측정 264)를 **둘 다** 덮는다. C는 JAEA 리뷰와 겹친다 |
| **E2** 심사 | 6 · 보완 | **8 · 통과** | 5 · 보완 | B는 매핑 담당 AE(라돈·공간분석·ML)와 후쿠시마 방사생태 AE 양쪽에 배정할 수 있다. 리뷰어 풀이 가장 두껍다 |
| **E3** 무결성 | 6 · 보완 | **8 · 통과** | 6 · 보완 | B에서는 자기인용이 3–5편 주변부로 내려간다. self-promotion 리스크 최소 |
| **R1** 방사생태 | 6 · 보완 | 7 · 보완 | 6 · 보완 | B 지지. 다만 라돈은 지질·건물 요인, ¹³⁷Cs는 침적 후 이동이 지배한다. 비교 축을 "물리"가 아니라 "**지도가 내리는 결정**"으로 세워야 억지 비교가 안 된다 |
| **R2** 분광 | 7 · 통과 | 7 · 보완 | 5 · 보완 | A의 보정층은 B 안에서 "분류 오류의 상류 원천"으로 살아야 한다. 버리면 측정 쪽 독자가 이탈한다 |
| **R3** 지구통계 | 6 · 보완 | **9 · 통과** | 4 · 중단 | B는 F1 요건(가설 + 문헌 검증)에 정확히 맞는다. 임계 근처 분류 오류, 초과확률 지도, 공간 CV — 지구통계에서 성숙했는데 사고 매핑에서 덜 쓰는 도구들이다 |
| **평균** | **6.2** | **7.8** | **5.2** | |

## 6인 디스커션

- **E1:** B다. JER 매핑에서 가장 많이 인용되는 게 라돈이고, 가장 많이 쌓인 데이터는 후쿠시마다. 둘을 처음 맞대는 리뷰는 양쪽 독자를 다 잡는다.
- **R3:** 가설이 반증 가능하다. 두 공동체 논문을 같은 코딩표로 읽으면 "임계값 명시 / 분류 지표 보고 / 초과확률 제시 / 검증 설계" 비율이 숫자로 나온다. 차이가 안 나오면 가설이 깨진다. 그게 F1이 말하는 검증이다.
- **R1:** 비교 축이 핵심이다. "라돈과 세슘은 다르다"는 반론은 "지도가 내리는 결정은 같다(임계 초과 여부)"로 막는다.
- **R2:** A안의 보정층(검출기 응답, 선량률↔침적량 변환, 고도 보정, 시간 정규화)은 B의 4장으로 넣자. 임계 근처에서는 작은 계통오차가 분류를 뒤집는다. 이게 A를 B 안에서 살리는 논리다.
- **E2:** 라돈 쪽 전문가가 "우리가 이미 한 얘기"라고 할 수 있다. 그래서 주인공은 사고 매핑이고, 라돈은 **이미 답을 가진 참조 공동체**로 세운다. 역방향 이전(사고 쪽의 다중 플랫폼 융합·시간 동학 → 라돈 쪽)도 한 절 둬서 일방적 훈수로 안 보이게 한다.
- **E3:** 가이드라인/체크리스트로 끝내자. ²¹⁰Pb 리뷰가 "performance tests, and guidelines"로 피인용 상위에 있다. 이 저널 독자는 쓸 수 있는 결론을 인용한다.
- **R3:** 가능하면 공개 데이터로 소규모 시연 하나를 넣자. 같은 후쿠시마 공개 지도를 R²로 평가했을 때와 임계 분류 오류로 평가했을 때 방법 순위가 바뀌는지. 새 계산이지만 **공개 데이터 재분석**이라 J39 재게재 문제가 없다.
- **E1:** 시연은 Box 하나로 한정. 리뷰가 원저로 변하면 안 된다.

## 합의 (R3)

```
🏛 EDITOR BOARD R3 — 스토리 재설계 · JER
  E1 : 통과 · B. 상위 2클러스터 동시 포괄
  E2 : 통과 · B. 매핑 AE + 방사생태 AE 이중 배정 가능
  E3 : 통과 · B. 자기인용 주변부화
  R1 : 보완 · 비교 축 = '지도가 내리는 결정'
  R2 : 보완 · A의 보정층을 '분류 오류의 상류 원천' 장으로 흡수
  R3 : 통과 · 가설 반증 가능, 공개데이터 시연 Box 1개
  ─────────────────────────
  합의 : 스토리 B 채택. A는 B의 한 장으로 흡수, C는 폐기
  소수 : E2 — 라돈 공동체 반발 대비, 역방향 이전 절 필수
```

## 확정 스토리 (B)

**가제**
*Estimation or classification? What post-accident contamination mapping can learn from radon priority-area delineation*
(대안: *Maps that decide: threshold-oriented mapping of environmental radioactivity across radon, terrestrial gamma and accidental ¹³⁷Cs*)

**가설 (반증 가능)**
환경방사능 지도는 대부분 임계값 결정(라돈 기준농도, 귀환·제염 목표선량, 오염구역 등급)에 쓰인다. 라돈 매핑 공동체는 법정 기준에 묶여 지도를 **분류 문제**로 다루고 분류 불확도를 보고한다. 사고 매핑 공동체는 데이터가 훨씬 조밀하지만 지도를 **연속 추정 문제**로 평가한다(R², RMSE). 그래서 결정이 실제로 갈리는 **임계 근처의 오류**는 보고되지 않는다.

**검증:** 두 공동체(+ 배경감마) 논문을 같은 코딩표로 전수 코딩 → 보고 관행의 차이를 정량화

| 코딩 항목 | 내용 |
|---|---|
| D1 | 지도가 지원하는 결정과 임계값을 명시했나 |
| D2 | 평가 지표 — 연속(R², RMSE) / 분류(오분류율, 민감도, IoU) / 둘 다 |
| D3 | 초과확률·불확도 지도를 제시했나 |
| D4 | 검증 설계 — 없음 / random CV / spatial CV / 독립 검증 |
| D5 | 상류 보정(검출기 응답, 선량률↔침적량, 고도, 시간)을 했나, 그 불확도를 전파했나 |
| D6 | 표본 설계가 경계(임계 근처)를 겨냥했나 |

**골격**

| 장 | 내용 |
|---|---|
| 1 | 지도는 결정을 내린다 — 세 공동체의 임계값과 결정 구조 |
| 2 | 리뷰 방법 — 체계 검색, 코딩표, 코더 검증 |
| 3 | 라돈·배경감마: 분류 문화 (RPA, 오분류, 초과확률, 매핑법 비교연습) |
| 4 | 사고 ¹³⁷Cs: 추정 문화 (항공·차량·보행 통합, 베이지안 융합) + **분류 오류의 상류 원천** (기존 A안 보정층) |
| 5 | 코딩 결과 — 가설 검증 |
| Box | 공개 후쿠시마 지도 재분석: R² 기준 vs 임계 분류오류 기준에서 방법 순위가 바뀌는가 |
| 6 | 이전 — 사고→라돈(다중 플랫폼 융합·시간 동학) / 라돈→사고(초과확률·경계 표본·분류 검증) |
| 7 | 보고 가이드라인 (체크리스트) |
| 8 | 전망 — 비상 초기 단계, 재귀환 결정 |

**왜 지금인가:** 체르노빌 40년·후쿠시마 15년(2026), EU BSS 라돈 행동계획 갱신 주기, 후쿠시마 귀환곤란구역 해제 결정이 계속 지도에 근거함

**자기인용 (주변부, 3–5편):** J62(적응 탐사 = 경계·hot-zone 검출, 6장) · J39 Table 5(검증 설계, 4·5장) · J61(현장 NaI 응답, 4장) · Bae et al. 2025(침적 구동요인, 4장) · J50(선택)

## 다음 할 일 (R3)

- [ ] Step 3a: 코딩표 D1–D6 정의서 + 포함/배제 기준 → 6인 건별 판정
- [ ] Step 3b: 체계 검색 — 라돈/RPA 매핑, 배경 감마 매핑, 사고 ¹³⁷Cs(침적량·공기선량률) 매핑. JER 우선, 이후 확장. 목표 코딩 대상 ≥ 60편 (공동체별 ≥ 20)
- [ ] Step 3c: Box 재분석용 공개 데이터 확인 (JAEA EMDB 항공·차량 지도)
- [ ] 투고 게이트 유지: J39 저장소 Fig. 7 코드 정리

---
---

# Step 3a — 코딩 프로토콜 확정 · 2026-11-28

(대화 본문에 6인 건별 판정·디스커션 전문 게시. 여기에는 합의만 기록)

- 범위: OpenAlex + Crossref (+ Scopus, Ku 경유), 1990–2026. JER + RPD, Sci Total Environ, J Eur Radon Assoc, J Radiol Prot
- 포함: 측정 기반 지도 + 측정-모델 융합 지도 (라돈 / 지표 감마 / 사고 ¹³⁷Cs). 배제: 확산모델 단독, 점 측정, 리뷰, 초록
- 코딩표: D1 결정·임계 / D2 지표(N·C·K·B, K는 분류 오류를 수치로 보고한 경우만) / D3 불확도(0–3) / D4 검증(N·R·S·I·T) / D5 상류 보정(공동체별 대응층 표) / D6 표본 설계(0–2)
- 표본: 공동체당 30편, 총 90편. JER 전수 + 10년 단위 층화 무작위 추출(시드 공개)
- 코더: Claude 1차 → Ku 20% 검증(사람) → 블라인드 AI 재평정, 항목별 κ. 공시 시 두 검증을 분리 표기
- 주 가설: D2의 K·B 비율이 라돈 > 사고, 차이 ≥ 20%p이고 95% CI가 0 비포함일 때 지지. 부가설 D3
- 다음: Step 3b 체계 검색 → PRISMA 1차 건수 → 6인 판정

---

# 사전문의 재판정 · 2026-11-28

- Guide for Authors 재확인: 리뷰 요건은 "novel interpretation" + 가설·인용 검증 + 철저성. 초청은 virtual special issue에 한정되고 "All other papers should be submitted as research papers or reviews." 사전문의·제안서·투고 전 에디터 연락 안내 없음
- 판정: E1·E2·E3 중단, R1·R2 기권, R3 조건부 통과
- 합의: **사전문의 폐기, 일반 투고 직행.** 커버레터 첫 단락에 가설·검증 설계·차별점. 핸들링 에디터는 제안만
- 할 일 변경: [삭제] pre-submission inquiry 초안 / [삭제] 편집장 사전문의 여부 / [추가] 커버레터 초안 (Step 8 이후)

---

# 제안서 트랙 · 2026-11-28 (Ku 결정: 요건은 아니지만 편집장에게 제안)

- 양식: TrAC 제안서 구조(Q1 중요성 ≤100 / Q2 가설·검증 ≤100 / Q3 독자 ≤60 / Q4 선행 리뷰 10편 + 차별점 / Q5 구성·핵심문헌 / 분량·일정 / 자격). LaTeX → PDF 3쪽
- 인용 DOI 22개 Crossref 검증. 정정: Hirose & Povinec 2022, Sanada 2023 v21, Almaz 2026 v291, Petermann & Hoffmann 2025, Kaygorodov 2026
- v1 보드 수정 8건 반영 → v2 (Q1 94단어, Q2 100단어)
- Gmail에서 확인: J39 R2는 EiC Sheppard 핸들링, 게재 승인은 AE Javier Guillén
- 커버메일 합의: 질문 1개, 핸들링 에디터 지정 없음, J39는 사실 한 줄. Gmail 초안 작성(첨부 = 제안서 PDF + CV)
- **수신 주소 미확인** — 초안 수신자는 Ku 본인 주소(자리표시). 편집장 직통 주소 확인 후 교체·발송은 Ku가

---

# 제안서 발송 · 2026-11-28 16:12 KST

- 수신: sheppards@ecomatters.com (Europe PMC 교신주소 2003–2019 일관) · 참조: fhwm0448@gmail.com (Ku 추가)
- 첨부: JER_ReviewProposal_Kang.pdf (v2) + CV_Ku_Kang.pdf
- 발송 직후 반송 없음
- 보드 합의: 회신을 기다리는 동안 Step 3b(체계 검색) 병행. 회신이 없어도 원고는 일반 투고로 진행
- 리마인드: 2주 무응답 시(12/12경) 짧게 1회

---

# 제안 회신 · 2026-11-30 12:08 KST

- 발신: Dr. Sheldon Landsberger (AE, JER — Special Issues and Reviews, UT Austin), 참조 Sheppard
- 내용: Sheppard가 전달. 제안을 "excellent choice for a review"로 평가. 투고 시 쪽번호를 연속으로 매기고 article type은 "review article" 선택. **Landsberger가 직접 심사 과정을 맡음**
- 보드 합의: 원고 작업 재개(Step 3b). 핸들링 에디터가 감마분광·측정 전문가(자체감쇠 리뷰 저자)이므로 R2 축(4장 상류 보정)을 강화. 자체감쇠 리뷰는 L1 위임 근거로 정확히 인용하되 과잉 인용 금지. 회신 감사 메일 1통

---

# 패널 v2 (에디터 3 + 전문가 2) · 초안 v0.1 · 2026-12-01

- 에디터: E1 편집장(방사생태) · E2 핸들링 AE(리뷰·특별호, 감마분광) · E3 매핑 AE(라돈·공간분석·ML)
- 전문가: X1 라돈·지질기원 매핑 통계가 · X2 사고 후 방사성 세슘 측정·지도 통합 전문가 (expert_personas_v2.md)
- 레퍼런스 65편 Crossref 검증, 전부 인용. 자기인용 6편 8회, 6개 장에 분산
- 초안 v0.1: elsarticle, 25쪽, 본문 약 2,400단어, 연속 쪽번호, PENDING 9곳(코딩 결과·Box·κ·PRISMA·worked example·AI 공시·저장소 DOI·결론)
- 패널 합의 순서: ① 체르노빌·해양방출 문헌 보강 ② 코딩표 v2 동결 + 체계 검색(PRISMA) ③ 코딩(Claude 1차 → Ku 20% 검증 → AI 블라인드 재평정) ④ 4.3 worked example + Box(공개 데이터는 Ku가 내려받아야 할 수 있음) ⑤ 결과·결론 작성 → 본문 9,000단어

---

# ① 체르노빌·사고 문헌 보강 · 2026-12-01 → 초안 v0.2

- OpenAlex(제목 Chernobyl/Chornobyl × 초록 map·kriging·interpolation 등) 65편 → 12편 선별, Crossref 검증, 레퍼런스 77편
- 4.2절 신설 "Forty years of Chernobyl maps": 유럽 국가별 침적 지도, 근접구역 연료성분·90Sr 지도, DB, 2026 항공감마, 구역 지정, 초기 ML·BME 불확도 연구
- 2.2절: 해양 퇴적물·해수 지도 제외 명시
- 패널 합의: 체르노빌 지도는 구역 지정에 처음부터 쓰인 분류 도구였고, 일찍부터 불확도를 다룬 연구도 있음 → 가설 판정은 그대로 두되 사고 공동체 내부를 체르노빌/후쿠시마로 층화하는 부분석을 코딩 전에 사전 명시. 구역 등급 근거(DOI 문헌) 확보는 PENDING
- 다음: ② 코딩표 v2 동결

---

# ② 코딩표 v2 동결 · 2026-12-01 → Supplementary S1 v2.0, 초안 v0.3

- S1_codebook.tex sha256 e557c04ee36864ce184fd00fc6d2889e56d888cade99ef3e3a1992862d2c03d3 (동결 시점)
- 패널 반영: D0 decision은 저자 명시만 인정(X2), K는 임계값 기준 정량 분류오류만 인정 + 등선량선 비교는 F1 플래그(X2), D5 NR≠N(E2), D4 다중선택(E3), 표본 중단 규칙 decision ≥20/공동체·총 90–150(X1), Newcombe CI + 지지/불지지/결론유보 3분 판정(X1), 공개 저장소 타임스탬프 사전등록(E1·E3)
- 검정력 점검: 20 vs 20에서 실제 차이 0.20이면 결론유보 가능성 큼 → 3분 판정 규칙으로 대응
- 남은 조치: 사전등록 저장소(Ku 결정) → ③ 체계 검색

---

# ③ 체계 검색 1단계 · 2026-12-01

- OpenAlex 식별 2,973 → 중복 제거 2,916 → 제목·초록 제외 733 / 포함 1,329 / 초록 없음(전문 확인) 854. JER 후보 228
- 사고 공동체: 후쿠시마 137, 체르노빌 100 (층화 부분석 가능)
- 문제: OpenAlex·Crossref에 Elsevier(JER 포함) 초록이 거의 없음, Semantic Scholar는 키 필요 → Scopus 내보내기로 보완(박사님 한양대 접속)
- 패널 합의: ① Scopus 내보내기로 초록 공백 해소 + 프로토콜의 "Scopus 보완" 이행 ② 규칙 기반 1차 선별 검증: 무작위 50건 박사님 확인(제외 25·포함 25), 오분류율 보고 ③ 라돈 925건은 과다하지만 표본 추출·중단 규칙으로 처리, 검색식은 고치지 않음(동결 후 검색식 변경은 편향) ④ 다음: Scopus 병합 → JER 전수 전문 선별 → 층화 추출
- 로컬 git: 커밋 2개(동결 5e4a676, 검색 61b9525). GitHub 원격은 박사님이 빈 레포 생성 후 연결

---

# ③ 체계 검색 2단계 진행 · 2026-12-01 19:5x KST

- GitHub 원격 연결: bisu9082/jermap (main, 커밋 3개 push)
- Scopus(한양대 outer-proxy 경유, 기관 접근 확인) 고급검색 실행·CSV 내보내기 완료(인용정보 + 초록·키워드 + 원문 언어)
  - R 2,055건 · G 307건 · A 439건 (OpenAlex: 2,253 · 295 · 425)
- 파일은 박사님 PC 다운로드 폴더에 저장됨 → 세션 폴더 접근 승인이 막혀 아직 가져오지 못함

---

# ③ 체계 검색 2단계 완료 · 2026-12-01 23:1x KST

- Scopus CSV 3개 병합: 고유 3,660 → 제외 1,253 / 포함 2,274 / 초록 없음 133. JER 초록 공백 191 → 3
- JER 제목·초록 포함 232편(R 112, G 25, A 95). A 포함: 후쿠시마 223, 체르노빌 204
- 데이터 메모: G Scopus 화면 307 vs 내보내기 251
- 저장소가 공개 → Scopus 원본·초록 파일 .gitignore, 판정 결과만 커밋(a84ee27). 이전 커밋(5e4a676~9ad3a46)에 OpenAlex 초록 포함 raw 파일이 이력에 남아 있음 → 이력 정리 여부 박사님 결정
- 선별 검증 50건(blind) 박사님 다운로드 폴더에 저장
- 패널 합의 순서: ① 박사님 50건 검증(병행) ② JER 232편 전문 적격성 확인 → D0 분류 우선(결정 용도 20편 도달 여부 판단) ③ 비JER 층화 추출 ④ 코딩

---

# 선별 검증 (전문가 페르소나 시행) · 2026-12-01 23:3x KST

- 박사님 지시로 50건 검증을 X1·X2 페르소나가 블라인드로 시행 → AI 페르소나 검증으로 명시(사람 검증 아님)
- 1차(v2 규칙): 일치 0.68, κ 0.36, 민감도 12/15 → 규칙 수정 → 2차 새 50건(v3): 민감도 14/15 → 건강영향 제외 규칙 삭제 → 최종 규칙: 두 표본 합산 민감도 30/30, 정밀도 30/54
- 최종 제목·초록 포함: R 1,255 · G 254 · A 437(후쿠시마 219, 체르노빌 204). JER 포함 237 + 초록 없음 3
- 패널 합의: 민감도 우선 확보 완료. 정밀도가 낮은 부분(약 절반)은 전문 적격성 단계에서 제거. 다음 = JER 240편 적격성·D0 1차 분류(초록 기반) → 결정 용도 20편 도달 여부 → 비JER 추출

---

# JER 240편 초록 기반 적격성 + D0 1차 분류 · 2026-12-01 (밤)

판정자: X1(R·G), X2(A) — AI 페르소나, 초록 기반 잠정값. 결과: `search/jer_eligibility_d0.csv`, 판정 스크립트 `search/jer_judge.py`

| 군 | n | 적격 Y | 불확실 U | D0=decision 확정 | decision 후보(dec?) |
|---|---|---|---|---|---|
| R | 119 | 62 | 21 | 18 | 18 |
| G | 26 | 17 | 4 | 0 | 0 |
| A-FK | 58 | 28 | 8 | 2 | 6 |
| A-CH | 32 | 8 | 4 | 0 | 0 |
| A-OT | 5 | 0 | 0 | 0 | 0 |

## 개별 평가
- E1(편집장): R은 JER만으로 20편 거의 확정. A가 2–8편이라는 건 가설 방향과 일치하지만 아직 '결과'가 아님 — 원고에 쓰면 안 됨.
- E2(담당 AE): 적격 Y+U가 이미 152편 → 프로토콜 상한 150과 충돌. 코딩 전에 해결해야 함. 지금 고치면 정당한 사전 수정, 코딩 후 고치면 사후 조작으로 읽힘.
- E3(매핑 AE): R은 대부분 JER, A는 대부분 비JER에서 채워질 것 → 학술지 구성이 두 군에서 달라지는 교란. JER 한정 민감도 분석 필요.
- X1(라돈 통계): R의 dec? 18편 중 상당수는 RPA 지정 근거 지도 — 전문 확인하면 dec로 올라갈 것. 무작위 비JER R 일부는 넣어야 'JER 라돈 문화'만 본 게 아니라는 방어가 됨.
- X2(사고 측정): 초록은 의사결정 목적을 과소보고함(구역 해제·귀환 판단이 본문에만 있음). A의 trend/proc 중 일부는 전문에서 dec로 바뀔 수 있음. 체르노빌 0편은 JER 출판 성격 탓일 수 있어 비JER에서 확인 필요.

## 토론 → 합의
1. 코딩 착수 전 프로토콜 사전 수정안 A1을 별도 문서로 기록(동결된 코드북 해시는 유지, 수정 사유·일시 명시):
   - D0 분류(적격성+D0)는 전수, 전체 코딩(D1–D6)은 상한 150 적용으로 분리
   - 전체 코딩 대상 = D0=decision 전부(R ≥20, A는 찾은 만큼 전부) + G 15 + 남는 예산을 비결정 R/A 무작위로
   - 비JER A 342편은 seed 20261201 순서로 초록 D0 분류 → 결정 후보부터 전문 확인, 20편 도달 또는 소진 시 종료(기존 '소진 시 종료' 조항과 정합)
   - 비JER R 무작위 20편 추가, 1차 분석에 학술지(JER 여부) 민감도 분석 추가
2. 순서: ① A1 수정안 박사님 승인 → ② 비JER A 초록 D0 분류 → ③ 결정 후보 전문 확보(한양대 프록시) → ④ 코딩
3. 원고에는 아직 아무 숫자도 넣지 않음(PENDING 유지)

---

# ② 비JER 사고 지도 초록 D0 분류 · 2026-12-02 00:xx KST

- 수정안 A1 박사님 승인(23:35) → `protocol/amendment_A1.md`
- 비JER A 372편(초록 342 + 초록 없음 30), seed 20261201 decade 셔플 순서로 X2 판정 → `search/nonjer_A_eligibility_d0.csv`
- 비JER R 무작위: 셔플 순서대로 적격 Y 20편 찰 때까지(R1–R81) X1 판정 → `search/nonjer_R_random_triage.csv`

| 집합 | 적격 Y | U | decision | dec? |
|---|---|---|---|---|
| 비JER A-FK (182) | 64 | 50 | 5 | 8 |
| 비JER A-CH (178) | 59 | 40 | 7 | 12 |
| 비JER A-OT (12) | 3 | 1 | 0 | 0 |
| A 합계(JER 포함) | — | — | **14** | 26 |
| 비JER R 무작위 20 | 20 | — | 1 | 8 |

## 개별 평가
- X2: A 확정 14, 후보 26 → 전문에서 6편 이상 올라오면 20 도달. 지역 구역화·제염 범위·귀환 판단이 본문에서 명시되는 경우가 많아 도달 가능성 높음. 단, 검색 단계의 CH/FK 하위 태그가 틀린 건(네덜란드 감시망, 도쿄 하천 등)이 있어 전문 단계에서 하위군 재지정 필요.
- X1: 비JER R 무작위 20편 중 9편이 결정 용도 후보 → JER R(36/83)과 비슷. 학술지 교란은 R 쪽에서는 작아 보임.
- E1: A의 결정 용도 비율이 R보다 확연히 낮다는 건 가설의 전제(결정 지도 자체가 드묾)이지 가설 검정이 아님. 1차 추정치는 결정 지도 안의 K/B 비율 — 아직 0편 코딩.
- E2: 전문 확보 대상 96편(DOI 없음 일부) — 코딩 상한 150 안에 G 15 + 비결정 무작위 채움까지 들어감. 예산 OK.
- E3: 체르노빌 결정 지도(7+후보 12)는 대부분 러시아·우크라이나어권 학술지 — 전문 확보 실패가 하위군 편향이 될 수 있음. 확보 실패는 사유와 함께 PRISMA에 기록.

## 합의 → 다음 순서
③ 전문 확보 96편(`search/fulltext_candidates.csv`): 한양대 프록시로 박사님 Chrome에서 진행, PDF는 공개 저장소에 올리지 않음 → 전문 D0 확정 + 하위군 재지정 → ④ 코딩(결정 지도 우선, G 15, 비결정 채움)

---

# ③ 전문 확보 + 전문 D0 확정 · 2026-12-05 04:xx KST

- 박사님 팀이 Google Drive에 96편 중 87편 확보. Drive 커넥터로 내려받아 작업공간에서만 텍스트 추출(PDF·본문은 저장소에 올리지 않음). 10 MB 넘는 4편은 Drive 텍스트 변환본 사용
- 미확보 9편: nonJER-A 26·45·61(구소련 기상·수문 학술지), 168, 272, 306 / nonJER-R-rand 7, 16, 23 → PRISMA에 "전문 미확보"로 기록
- 판정: 결정 목적 문장 자동 추출 → X1(R)·X2(A)가 전문에서 확인. 코드북 규칙대로 "저자가 결정 용도를 명시한 경우만 decision". 경계 사례는 flag(박사님 20% 검증에 우선 포함)
- 결과 `search/fulltext_d0.csv`

| 집합 | 대상 | decision | 비결정 | 미확보 |
|---|---|---|---|---|
| JER-R | 36 | 28 | 8 | 0 |
| JER-A | 8 | 3 | 5 | 0 |
| 비JER-A | 32 | 20 | 6 | 6 |
| 비JER-R 무작위 | 20 | 6 | 11 | 3 |
| **R 합계** | | **34** | | |
| **A 합계** | | **23** (지도 적격성 확인 필요 3) | | |

## 개별 평가
- X1: R 34편 → 정지 규칙(≥20) 충족. JER-R의 초록 'dec?' 18편 중 대부분이 전문에서 RPA 지정 목적을 명시. 오스트리아 RP 지도(13)·국경 지수 지도(15)처럼 위험 등급을 나누면서도 용도를 쓰지 않은 경우는 규칙대로 비결정 + flag.
- X2: A 23편(적격성 확인 3편 제외해도 20) → 충족. 초록에서 'dec?'였던 사고 논문 상당수가 본문에서 제염 우선지역·귀환·토지이용 결정을 명시. 반대로 JER-A 초록 후보는 8편 중 3편만 남음 — 초록이 과대평가한 경우도 있음.
- E1: 정지 규칙이 양쪽 다 충족됐으니 추가 표본 추출 없이 코딩으로. 1차 가설 검정(결정 지도 안의 K/B 비율)은 아직 0편 — 원고 수치는 계속 PENDING.
- E2: 미확보 9편 중 6편이 사고 지도, 그중 3편은 구소련 학술지 → 체르노빌 하위군 편향 가능성. 민감도 분석에서 "미확보 = 결정 지도이면서 K/B 아님/맞음" 두 극단 대입으로 경계를 보고.
- E3: flag 14편은 박사님 20% 검증 표본에 반드시 포함. 사람 판정과 AI 판정은 합치지 않고 κ만 보고.

## 합의 → 다음 순서
④ 코딩(D1–D6): ① 결정 지도 57편(R 34 + A 23) 1차 코딩(인용문 포함) → ② 감마 G 15편 → ③ 비결정 무작위 채움(상한 150 내) → ④ 박사님 20% 검증(flag 우선) → ⑤ 블라인드 AI 재코딩 → κ

---

# ④-① 결정 지도 57편 1차 코딩 (Claude, D1–D6) · 2026-12-05 05:xx KST

- 결과 `search/coding_firstpass_decision.csv` (코드만, 인용문은 비공개 작업공간 `quotes_auto.csv` — 저작권·공개 저장소 문제로 커밋 안 함)
- 방법: 항목별 단서 문장 자동 추출 → 분류 오류(K) 후보는 문맥 확인(kgrep) → X1·X2가 코드 부여. 낮은 확신·적격성 의문은 notes/elig_check에 기록
- 적격성 재확인 7편(A 6: #45·46·48·57?·58·69, R 1: #12) — 리뷰/개요, 분산모델 기반, 침식모델 등

## 잠정 결과 (1차 코딩, 미검증 — 원고에 쓰지 않음)
| | R (n=34) | A (n=23) |
|---|---|---|
| D2 ∈ {K,B} | 6 (0.18) | 1 (0.04) |
| D3 = 3 (초과확률) | 11 | 3 |
| D1 = 2 (수치 기준) | 26 | 9 |
| D4 최강 = I | 3 | 9 |

- Δ = 0.13, Newcombe 95% CI [−0.06, 0.30] → 사전 규칙상 **판정 보류(inconclusive)** 영역. 적격성 의문 제외 시 Δ = 0.12 [−0.11, 0.29]

## 개별 평가
- X1: R에서 K는 Bossew 계열(#20·21), 노르웨이(#24·25), 경계 이론(#28), 광산 도구(#43) — 분류 문화가 한 학파에 몰려 있음. RPA 지정 논문 대다수(23/34)는 지표 없음(N) → "라돈은 분류를 검증한다"는 서사를 그대로 쓰면 과장. 원고 §3 톤 조정 필요.
- X2: A는 연속 지표(C)와 독립 검증(I)이 오히려 많음 — 사고 쪽을 "검증 안 한다"로 그리면 허수아비. 차이는 '검증 여부'가 아니라 '임계값에서 검증하느냐'. #8만 혼동행렬(B). #7은 ~5% 오분류를 언급하나 인용인지 자체 결과인지 확인 필요.
- E1: 가설 문장의 핵심 차이는 D2보다 D1(수치 기준 명시)·D3=3(초과확률)에서 더 크게 나타남. 1차 결과는 사전 규칙대로 inconclusive로 보고하고, 2차 지표는 탐색적임을 명시.
- E2: 적격성 의문 6편을 빼면 A가 17편 → 정지 규칙(≥20) 미달 가능. 미확보 6편(A) 재확보 시도 또는 비JER A 추가 확인이 필요.
- E3: #7·#8은 교신저자 연구실 관련(저장소 링크) → 이해상충 각주 + 블라인드 AI 재코딩에서 특히 비교.

## 합의 → 다음 순서
1. 적격성 의문 7편 판정 확정(코드북 제외 기준 적용) → A가 20 미만이면 미확보 A 6편 재확보 요청 + 비JER A 후보 중 미확인분 확인
2. #7 오분류 수치 출처 확인
3. 감마 G 15편 → 비결정 무작위 채움
4. 박사님 20% 검증(K 7편 + flag 우선 포함) → 블라인드 AI 재코딩 → κ

---

# 수정안 A2 — 검증 범위 축소 · 2026-12-05 04:22 KST

- 박사님 질문 "코드북이 꼭 필요한가" → 패널 5인 모두 유지 의견(JER의 가설 검정 요건, AE가 승인한 제안서 설계, 판정 보류 결과 직후 방법 폐기는 무결성 문제)
- 합의: 코드북 유지, 사람 20% 검증·블라인드 AI 재코딩·κ는 D0–D3만. D4–D6은 1차 코딩값을 "미검증 단일 코더" 기술통계로 보고
- 박사님 승인, 필요 시 재확대(추가 수정안으로 기록) → `protocol/amendment_A2.md`
- 다음: 적격성 의문 7편 확정 → (A < 20이면) 사고 지도 보충 → 감마 15편 → 비결정 채움 → 20% 검증(D0–D3)

---

# ④-② 적격성 의문 7편 확정 · 2026-12-05 04:3x KST

| # | 판정 | 근거(코드북 포함·제외 기준) |
|---|---|---|
| 12 홍콩 사무실 | 제외 | 공간 지도 없음 — 지역 비율 통계모델 |
| 45 우크라이나 복원 원리 | 포함 | QGIS 경관 지도화·생태계 임계도 분류 지도 자체 생산 |
| 46 도쿄권 지자체 대응 | 제외 | 활동 보고, 공간 예측 없음 |
| 48 버드나무 SRC | 포함 | 측정 침적 지도 + 토양도 GIS 결합 적합성 지도 |
| 57 목초지 복귀 | 포함 | ¹³⁷Cs·⁹⁰Sr 오염밀도 지도 작성 명시 |
| 58 Yasunari PNAS | 포함 | 일별 침적 관측과 분산모델 융합(측정+모델) |
| 69 침식 모델 | 제외 | 지도 대상이 토양 침식, 방사성세슘 아님 |

- #7의 "오분류 약 5%"는 Masoudi et al. (2020) 인용 → D2는 C 유지. Masoudi 2020은 사고 지도 K 후보 — 풀 포함 여부 확인 필요(§4 논의용)
- 결과: 결정 지도 R 33 · A 21 (CH 12 / FK 9) → 정지 규칙 유지
- 잠정(미검증): K/B 비율 R 6/33 vs A 1/21, Δ 0.13 [−0.07, 0.30] 판정 보류; D3=3 R 10/33 vs A 3/21, Δ 0.16 [−0.08, 0.35]

---

# 검색 민감도 점검 · 2026-12-05 04:4x KST

## 발견
- Masoudi 논문 2편은 **검색 풀에 있었음** — JER-A #65(2019, 토양 vs 항공 공간 특성)와 JER-A #70(2020, 비행선 간격 민감도, "classification error" 명시). 초록 D0가 oth로 분류되어 전문 확인 대상에서 빠짐
- → 구멍은 검색식이 아니라 **초록 단계 D0 분류의 위음성**: 방법 논문(proc/oth)이 본문에서 결정 용도(오염구역 경계 획정)를 명시하고 K를 보고할 수 있음
- 인용 추적(OpenAlex: Masoudi 2019·2020, #8, Bossew 2014 → 인용·참고 논문) — 풀 밖 관련 후보 5편(비행선 간격 2008, 미나미소마 선량 2019, 80 km 생태반감기 2020, 4개 조사 비교 2021, 크라우드소싱 베이지안 2021). 검토한 인용 연결망 대비 누락 소수 → 검색식 재현율은 양호, 보충은 PRISMA "기타 출처"로

## 점검 설계 (`search/sensitivity_fulltext_list.csv`, 40편)
1. 표적 15편: 초록 비결정 중 강한 단서어(classification error, 오염구역 경계, 오분류, 초과확률 등) + Masoudi 2019
2. 무작위 감사 20편(R 10, A 10, seed 20261205): 초록 비결정 판정의 위음성률 추정
3. 인용 추적 5편: 적격성부터 판정

## 개별 평가
- E1: 1차 추정치가 "결정 지도" 내부 비율이라, 결정 지도를 초록에서 놓치면 분모·분자 모두 흔들림. 위음성률을 숫자로 보고해야 심사 방어 가능.
- E2: 표적 15편은 전부 사고 쪽 — A의 K가 늘어나는 방향의 점검이라 가설에 불리한 방향을 스스로 찾는 것. 보고 가치 높음.
- E3: 무작위 감사는 R도 반드시 포함(대칭성). 위음성률이 R·A에서 다르면 그 자체가 편향.
- X1: R 초록은 'RPA 지정'을 앞세우는 관행이라 위음성이 적을 것으로 예상 — 그래도 10편은 확인.
- X2: Masoudi 2020이 결정 용도로 확정되면 A의 K가 1→2. 21편 중 2편이면 Δ는 거의 그대로지만, "사고 쪽에도 분류 검증 계보가 있다"는 서술은 §4에 반드시 들어가야 함.

## 합의 → 순서
① 40편 전문 확보(박사님 팀, 기존 Drive 폴더에 S 번호 파일명) → ② 전문 D0 판정 → 결정 지도로 확정되는 건은 수정안 A3로 추가 포함 + 위음성률 보고 → ③ 감마 15편 → ④ 비결정 채움 → ⑤ 20% 검증(D0–D3)

---

# 민감도 점검 결과 · 2026-12-05 06:0x KST

- 전문 확보 35/40 (+S04 웹 본문). 박사님 직접 다운로드(다운로드 폴더 jermap_S) — s04.pdf는 S03 중복
- 결과 `search/sensitivity_fulltext_d0.csv`

| 구분 | 확보 | 전문에서 결정 용도 | 비고 |
|---|---|---|---|
| 표적 | 12 | 0 | S04 Masoudi 2020: 방법 논문, 임계값 기준 분류 오류 정량(D2=B) |
| 무작위 R | 10 | 2 (S18, S20) | 위음성률 0.20 [0.06, 0.51] |
| 무작위 A | 8 | 1 (S32) | 위음성률 0.13 [0.02, 0.47] |
| 인용 추적 | 5 | 0 | S36 Sanderson 2008: 임계값 특징 Kappa(K), 적격성 미정 |

- 3편 추가 시(잠정): K/B R 6/35 vs A 1/22, Δ 0.13 [−0.07, 0.29] — 판정 보류 유지

## 개별 평가
- E1: 위음성이 R·A 모두 존재 → 결정 지도 모집단을 과소 포착. 다만 새로 찾은 3편 모두 K/B가 아님 → 1차 추정치 방향은 그대로.
- E2: JER는 "전수" 약속이므로 남은 JER 비결정 70편은 전문 D0까지 해야 일관됨. 비JER는 위음성률 보고 + 민감도 시나리오로 충분.
- E3: 무작위 표본이 작아 위음성률 신뢰구간이 넓음(R 0.06–0.51). 숫자보다 "존재한다"는 사실과 방향을 보고.
- X1: 라돈 쪽 위음성(S18·S20)은 초록이 "공간·시간 변이"를 앞세우고 본문에서 RPA 용도를 언급하는 유형.
- X2: 사고 쪽 분류 오류 정량은 결정 지도가 아니라 **방법 논문**(Masoudi 2020, Sanderson 2008)에 있음 — 이게 오히려 핵심 서사: 사고 분야는 분류 오차를 '설계 문제'로 다루고 '결정 지도 보고 관행'으로 옮기지 않았다.

## 합의 → 수정안 A3 제안(`protocol/amendment_A3_proposed.md`, 박사님 승인 대기)
1. 3편 결정 세트 편입 2. JER 남은 70편 전문 D0(전수 원칙) 3. 비JER는 위음성률 보고 + 민감도 시나리오 4. 분류 오차 정량 방법 논문은 전체 D0 합산 분석·§4 논의로

---

# A3 JER 전문 D0 전수 — 1차분(J01–J19) · 2026-12-05 06:3x KST

- 19편 Claude가 한양대 경유로 확보(J20에서 ScienceDirect 차단 → 중단, 나머지 51편 박사님 직접 확보 예정)
- 전문 판정: 결정 용도 3편 — J06(오스트리아 체르노빌, 임계값 초과확률 등치선 "의사결정자에게 유용", D3=3), J14·J15(MEXT 침적·선량 지도, "대책 수립 기초자료" — flag)
- 결정 세트(잠정): R 35, A 25 · K/B R 6, A 1 · D3=3 R 10, A 4
- X2: 사고 쪽은 초록에 결정 용도를 안 쓰고 본문 서론에 "대책 수립용"을 한 줄 넣는 유형이 많음 — 위음성의 주된 원천. J14·J15처럼 국가 지도 사업 논문이 대표적.
- E1: 추가된 사고 결정 지도도 K/B 없음 → 1차 추정치 방향 유지.

## 2026-12-05 — A3 step 2: JER full-text D0 census complete (J01–J70)
- Full texts J20–J70 retrieved by the PI; all 70 titles matched to list.
- Result: 12 decision maps (A 4: J06, J14, J15, J22; R 8: J45, J46, J49, J50, J51, J58, J68, J69); 57 nd; 1 ineligible (J70, regulatory comparison).
- 17 flagged for human verification priority.
- New decision maps coded D0–D3 (A2 scope). No new K/B.
- Tally: R 43 (K/B 6), A 26 (K/B 1). Δ = 0.10 [−0.07, 0.24] → inconclusive (unchanged). D3=3: R 11/43, A 4/26, Δ = 0.10 [−0.11, 0.28].
- Panel: E1 census closes A3-2, accept; E2 flags first in human 20%; E3 R-side RPA statements often hedged ("may help identify") — keep flag; X1 radon census adds decisions but no classification-error reporting, strengthens R-side "estimation framing" observation; X2 J22 borderline, keep with flag.
- Sequencing consensus: (1) human 20% verification incl. 17 flags → (2) blind AI recode/κ → (3) non-JER FN sensitivity scenario → (4) Methods/PRISMA update.

## 2026-12-05 — Human verification set-up (D0–D3, A2)
- Clarification (not an amendment): A2 "random 20%, flagged cases first" implemented as two tracks. Track A = stratified random 20% coded blind to first pass (κ); Track B = adjudication of K/B, eligibility and D0-boundary cases (final codes, excluded from κ).
- Track A frame: 192 full-text D0 judgements (87 candidates + 35 audit + 70 JER). Strata: included decision maps 69 → 14 (A5/R9); other 123 → 25 (A12/R13). Seed 2026120502. Key: search/verification_trackA_key.csv.
- Track B: 52 (B1 K/B 7, B2 eligibility 13, B3 D0 boundary 32). #8 adjudicated by co-author (COI). 11 overlap with Track A.
- Panel: X1 blind Track A, no first-pass codes in sheet; E3 D1–D3 entered only where verifier codes D0=decision; X2 B1 first; E2 overlap papers coded in A before B; E1 log as clarification.
- Sequencing: B1 → Track A → B2/B3 → κ + reconciliation; AI blind recode runs in parallel.

## 2026-12-05 — Deviation: human verifiers are co-authors (신명식, 이지희), not the corresponding author
- PI decision: the corresponding author does not verify; Track A (39) and Track B (52) split between two co-authors (seed 2026120503; overlap papers kept with the same verifier; #8 to 이지희 for COI). Assignment: search/verification_assignment.csv.
- Codebook §Coding and verification item 2 deviates ("corresponding author verifies") → record in S1 deviation log; disagreements still resolved by the corresponding author.
- Blinding caveat: both verifiers received the S01–S40 and J01–J70 lists (first-pass D0) before verification; instructed not to consult them during Track A. To be reported as a limitation for D0 κ on S/J items.
- Panel: X1 report κ by verifier and pooled; E1 deviation log entry mandatory; E2 balanced split 20/19 and 26/26; X2 B1 first; E3 no double-coding (workload), noted as limitation.

## 2026-12-06 — Verifier 1 (신명식) sheet returned (interim, verifier 2 pending)
- Completed 45/46 (S04/V18 pending: wrong PDF). Formulas/dropdowns intact. Returned file kept privately (contains quotes).
- Track A (n=19): D0 binary agreement 13/19, κ = 0.32 (approx. CI −0.13–0.77); 3 disagreements each direction. D1 0/4 agree (verifier codes 2 when any numeric threshold appears), D2 4/4, D3 2/4. 15/19 marked ambiguous.
- Blinding breach: V04, V17, V39 also in verifier's Track B sheet (first-pass codes visible) — design error in sheet construction; report κ with and without.
- Track B changes proposed: #15, #37, #59, J54 nd→decision; J15 decision→trend; J06 (Track A) decision→process; J50 D1 0→2; #96 exclude (news article, not peer-reviewed); #28, #43 eligibility doubtful (no spatial map; codebook exclusion "point listings without spatial prediction").
- Interim Δ scenarios (verifier-1 changes only): keep #28/#43 0.086 [−0.088, 0.215] inconclusive; exclude #28/#43 0.047 [−0.122, 0.171] → upper bound < 0.20 = "not supported".
- Panel: proposes A4 operational D0 rule and codebook-based eligibility calls be decided by the PI before verifier 2 returns; verifier 2 instructions unchanged; κ reported against original codebook, A4 applied at reconciliation.

## 2026-12-06 — A4 approved; eligibility re-screen of all 69 included decision maps (Claude first pass)
- A4 committed (protocol/amendment_A4.md).
- Own-map re-screen (search/a4_eligibility_rescreen.csv): exclude 9 (#28, #43 → A3-4 set; #11, #93, #17, J51, #90, #65, #72); hold 3 for human check (#10, #36, #45); #32 confirmed include (own municipality map).
- Clause-(ii) scan of 118 non-decision full texts: one new decision candidate, S01 (zones prioritised for contamination prospecting = named action; A side; provisional D1=1, D2=C, D3=0; no classification-error metric) → human check.
- Interim (verifier 1 + A4 first pass; verifier 2 pending): R 4/39, A 1/23, Δ = 0.06 [−0.10, 0.19] → upper bound < 0.20 ("not supported"), not final.
- Panel: E3 hold items go to verifier 2 where already assigned (#45) and to the PI for #10/#36; X1 strict-rule sensitivity and κ after verifier 2; X2 S04 result can move A-side K/B; E1 no further rule changes before verifier 2 returns; E2 sequencing unchanged.

## 2026-12-06 — Blind AI recode (80 papers) complete; verifier-1 three-coder results (interim)
- Blind recoder: 2 fresh agents, anonymised RIDs, texts + S1/A4 only. ELIG include 40 / exclude 40 (strict on own-map and mapped-quantity criteria).
- Track A verifier 1 (n=19), D0 binary: fp–hu 68% agree, κ 0.32, AC1 0.41; fp–ai κ 0.17, AC1 0.53; hu–ai κ 0.17, AC1 0.53; Fleiss 0.19, Krippendorff α 0.20. Without breached items (n=16): fp–hu κ 0.31, hu–ai κ 0.26. D2 fp–hu 4/4. (search/agreement_trackA_verifier1_interim.csv)
- Most disagreement is eligibility (own map / mapped quantity) and clause-(ii) reading, not purpose of clearly eligible maps.
- K/B items for PI: #28, #43 (eligibility; fp include, ai exclude, verifier 1 advises re-review); J50 (fp N, hu N, ai K — text reports local misclassification probability 31%/42% for GRP categories); #30 (fp N, ai K — 88% of >300 Bq/m3 cells inside RPA units; verifier 2 pending).
- Interim Δ hinges on these: J50+#30 as K and #28/#43 excluded → 6/39 vs 1/23, Δ 0.11 [−0.08, 0.26] inconclusive; neither K → 0.06 [−0.12, 0.20).
- Where fp = ai on D0 and K/B, verifier 2 cannot change the majority; verifier 2 is decisive for ~10 papers only.
- Panel: tie fallback for non-K/B two-coder ties = human verifier's code (human primacy); X1 report D0 reliability as low and treat adjudicated codes as primary; E3 decomposition ELIG vs D0-among-eligible reported as post hoc.

## 2026-12-06 — PI decisions on K/B items
- #28 EXCLUDE, #43 EXCLUDE (no own spatial map) → A3 item 4 set (pooled/§4). J50 D2 N→K (local misclassification 31%/42%, GRP classes 10/35).
- K-missing rescan of included decision maps outside the verified set: no new K (#7 cites Masoudi 2020's ~5% classification error — not its own; #44 "exposure misclassification" unrelated).
- Interim tally (verifier 2 pending; A4 re-screen exclusions applied; majority where final): R 5/37 (20, 21, 24, 25, J50), A 1/22 (#8), Δ 0.09 [−0.10, 0.24] → inconclusive. Pending verifier 2: #30 (K?), #8 (COI), and 8 papers where first pass and blind recoder disagree on D0/eligibility.
- Panel: wait for verifier 2; no further rule changes; next tasks that do not depend on verifier 2 = Methods (A1–A4) text and PRISMA counts draft.

## 2026-12-06 — Verifier 1 completed S04 (V18); blind recode of S04 redone
- Error found and fixed: the blind recoder's S04 text was the duplicate PDF (S03 content). Correct S04 text (journal HTML export) staged; S04 recoded by a fresh blind agent: include, process, D2 = B.
- S04 three coders: D0 fp not (process) / verifier 1 decision (borderline; zonation for decontamination planning mentioned as application) / blind not (process); D2 = B by all. Majority: not decision → stays in A3 item 4 pooled set; not in primary estimand. (If decision: A K/B 2/23.)
- Verifier 1 Track A now complete (n=20); agreement table updated (search/agreement_trackA_verifier1_interim.csv).

## 2026-12-07 — Verifier 2 (이지희) returned; full three-coder adjudication
- Verifier 2 sheet complete (Track A 19/19, Track B 26/26); formulas/dropdowns intact.
- Track A pooled (n=39) D0: fp–hu 72%, κ 0.41 [0.12, 0.69], AC1 0.46; fp–ai κ 0.42, AC1 0.63; hu–ai κ 0.32; Fleiss 0.36, Krippendorff α 0.36. Excluding 11 Track A items also in the same verifier's Track B (first-pass codes visible): fp–hu κ 0.54, α 0.48. Verifier 1 κ 0.26; verifier 2 κ 0.57. D2 fp–hu 80%, κ 0.67; F1 100%; D1 and D3 poor (n ≤ 10).
- Majority adjudication applied to all 80 (search/adjudicated_codes_verified80.csv). PI decisions retained (#28, #43 excluded; J50 K).
- PI items: #30 (fp N, hu K, ai K) and #8 (COI; B by all three).
- Primary (if #30 = K, #8 = B): R 6/36, A 1/22, Δ 0.12 [−0.07, 0.28] → inconclusive. Robust: every pre-listed scenario (#8→C, #30 not K, S04 or #26 as decision, both) remains inconclusive (Δ 0.08–0.17; all lower bounds < 0, all upper bounds > 0.20).
- Verifier 2 questions: #58 (FLEXPART + observations) = fusion → include per S1; S35 included but non-decision (no effect); #63 judged on substitute paper, excluded by all.
- Remaining: strict-rule (clause i) sensitivity needs clause tags for all decision maps; false-negative scenario; D3=3 secondary; Chernobyl/Fukushima, pre/post 2011, journal sensitivity.

## 2026-12-07 — PI confirmed #30 = K, #8 = B. Final decision set and all pre-specified analyses
- Final decision maps 58 (R 36; A 22: CH 11, FK 11). search/final_decision_set.csv; flow in search/prisma_final.md.
- Clause tags (blind agents, 58 maps): clause i 20, clause ii 38 (search/clause_tags.csv). Of 7 K/B maps, 2 (#30, J50) rest on clause i; #8 and #20/21/24/25 on clause ii.
- Results (search/results_primary_secondary.csv):
  - Primary K/B: R 6/36, A 1/22, Δ 0.12 [−0.07, 0.28] inconclusive.
  - D3=3: 11/36 vs 3/22, Δ 0.17 [−0.06, 0.36] inconclusive.
  - CH vs FK (within A): 0/11 vs 1/11.
  - Period: ≤2011 0/3 vs 0/7; >2011 6/33 vs 1/15, Δ 0.12 [−0.14, 0.29].
  - Journal: JER 6/32 vs 1/7; other 0/4 vs 0/15.
  - Strict D0 (clause i): 2/11 vs 0/9, Δ 0.18 [−0.15, 0.48].
  - FN scenario (A3; missed non-JER A maps carry audited K/B share 1/18): point 6/36 vs 2/44, Δ 0.12 [−0.02, 0.28]; upper FN 6/36 vs 5/100, Δ 0.12 [0.01, 0.27] — all inconclusive.
- Fix: FN scenario corrected (non-JER R random sample was fully checked in full text → no missed R maps).

## 2026-12-07 — Panel v3 (personas/panel_v3.md) · Fig. 1 PRISMA review, rounds 1–2
- Round 1 (rev3) scores: E1 R1, E2 R2, E3 R1, X1 R2, X2 R1.
  - Major: no duplicates-removed count; rule-based screen not labelled as automation tool; no sought/not-retrieved/assessed structure; primary analysis set confused with included studies; R/A split missing at nodes; unsampled records unaccounted.
- Rev4: PRISMA 2020 two-column identification; duplicates 2,114; automation tool 1,253; not sampled 1,775; sought 206 / not retrieved 14 (R 3, A 11) / assessed 192 (R 100, A 92); not decision-oriented 120; R/A at every node; adjudication split (−10 R8/A2, −5 R2/A3, +4 R3/A1); gamma footnote; caption defines R/A, refers to Table 2. Width 154 mm; ≈9.9 pt at 190 mm (two-column figure required).
- Round 2 scores: all R1 or A. Remaining: E2 — two-column production note; X1 — pre-specified pooled (all-purpose) analysis and gamma ≥15 coding (A1) not yet done → must be done or reported as deviation.
- Consensus sequencing: (1) pooled-analysis coding set (random non-decision fill + gamma 15; D2/D3 first pass + blind recode) → (2) Fig. 2 results → (3) results text/abstract.

## 2026-12-07 — Task: pooled-analysis coding set (A1 random fill + gamma), plan review
- Non-decision pool after adjudication: 120 full-text-assessed non-decision maps (R 54, A 66). A1 cap 150 − 58 decision = 92 slots → gamma 15 + random non-decision 77 (seed 20261201, proportional: R 35, A 42) (search/pooled_nondecision_sample.csv). Pooled estimate design-weighted (inverse sampling fraction per community).
- Coding: two independent blind AI coders (anonymised IDs; codebook S1 + A4; items ELIG, D1, D2, F1, D3); disagreements to a third blind coder; reported as AI-only (A2: no human verification for this set).
- Gamma: 21 JER gamma records eligible at abstract (search/gamma_fulltext_list.csv); full texts needed from the team (folder ~/Downloads/jermap_G, g01–g21).
- Panel scores on plan: E1 A; E2 R1 (state AI-only coding as a limitation in Methods); E3 R1 (pre-specify weighting before results); X1 A after weighting added; X2 R1 (keep CH/FK separate in pooled descriptives).

## 2026-12-07 — Pooled-analysis coding (77 random non-decision) complete
- Two blind AI coders: ELIG agreement 97% (κ 0.95), D2 96% (κ 0.90, AC1 0.95), D3 92% (weighted κ 0.86), D1 84% (κ 0.83), F1 86% (κ 0.72). 8 disagreements → third blind coder (clarification issued before C3: radon quantities in codebook are examples; radon-in-water-only excluded).
- Result: 39/77 eligible (R 16, A 23); 38 excluded (no own map / existing map as input / points). One non-decision K/B map (#26, R, B). D3=3 among non-decision: R 5, A 2.
- Pooled, design-weighted (inverse sampling fraction R 54/35, A 66/42), stratified bootstrap 4000 (seed 20261206):
  - K/B: R 0.124, A 0.017, Δ 0.107 [0.02, 0.21];
  - D3=3: R 0.308, A 0.106, Δ 0.203 [0.05, 0.36].
  - Descriptive secondary analysis; not subject to the primary decision rule.
- Gamma: awaiting full texts (21).

## 2026-12-07 — Fig. 2 (results), rounds 1–3
- R1 (v1): legends of b/c clipped; x labels of b/c overlapping; count column colliding with panel b; threshold label over primary CI. Scores E2 R2, E3 R2, X1 R1, X2 R1, E1 R1.
- R2 (v2): horizontal stacked bars, in-bar %, shared legend; remaining: y labels clipped in a, panel titles misplaced, b labels collide with counts. E2 R2 → fixed.
- R3 (v3): group separators in a; in-bar text 6 pt; "no events" flag; panel letters aligned. Scores: E1 A, E2 R1 (check 6 pt minimum after scaling to 190 mm: figure is 190 mm native → OK), E3 A, X1 A, X2 R1 (keep CH/FK split in text). Accepted.

## 2026-12-07 — §5 Results text, rounds 1–2
- Written: 5.1 decision maps and agreement (Table 4), 5.2 primary contrast, 5.3 secondary/sensitivity + D4–D6 descriptives, 5.4 where classification error is reported. 10 new references (Crossref-verified DOIs); BibTeX non-ASCII fixed.
- R1 findings: E2 M D4–D6 descriptives missing (pre-specified, A2) → added; X1 m "always favoured radon" false for other-journals row → "never favoured post-accident maps"; E1 m COI sentence vague → points to new Declaration of competing interest (nature of link pending from PI); fact check vs full texts: #24 = κ + classification matrices, #25 = share correctly classified (fixed); Table 4 re-laid (separate agreement / κ columns).
- R2 scores: E1 R1 (COI link text pending), E2 A, E3 A, X1 A, X2 R1 (§4 must reflect Chernobyl-only exceedance maps). Accepted.

## 2026-12-07 — PI: no competing interests; data on GitHub + Zenodo (DOI later). Abstract and highlights
- COI framing removed (Methods, §5, Fig. 2a label, Declaration: no competing interests). The #8 recoding scenario kept as a sensitivity analysis, justified by the zone-vs-map nature of its confusion matrix.
- Data availability: GitHub + Zenodo (URL/DOI pending).
- Abstract (≈249 words) and 5 highlights (≤79 characters each).
- R1: E1 M "pre-registered" overstates (frozen protocol sent to the journal, no registry) → "pre-specified"; E2 m "three coders" must say AI-assisted first pass → fixed; E1 m checklist items in abstract match Table checklist items 1–3 → OK; X1 A; X2 A; E3 m awkward "amendments produced" → rephrased.
- R2: all A/R1 → accepted.

## 2026-12-07 — §3/§4 aligned with results, rounds 1–2
- §3: "three practices follow" → "characterise the methodological literature"; new paragraph with coded reach in decision maps (D1=2 27/36, D3=3 11/36, K/B 6/36, no validation 16/27, spatial CV 1/27).
- §4.1: Fukushima decision maps 9/11 continuous only, 0 exceedance, 1 zone-vs-map confusion matrix. §4.2: all 3 post-accident exceedance maps are Chernobyl. §4.4: flight-line study quantifies classification error; correction layers 11/20, propagation once.
- Bug fixed: duplicate BibTeX key friedmann2017 (correlation paper vs classification-uncertainty paper) → new key friedmann2017unc; §5 citation corrected.
- R1: X2 M "were used for … decisions" overstates clause-(ii) maps → "made to support"; X1 m "about half" → "11 of 20"; E1 m duplication with §5 acceptable if brief and cross-referenced; E3 A; E2 A.
- R2: all A/R1 → accepted.

## 2026-12-07 — Fig. 1 caption overflow (PI) + checklist §7, rounds 1–2
- Fig. 1 problem: 154 × 197 mm figure at \textwidth plus a 9-line caption exceeded \textheight in the review layout; caption ran past page.
- Panel options: (a) float page [p] with height cap; (b) shorten caption, move procedure to §2.2; (c) compact figure vertically; (d) rotate/landscape. E2: (d) rejected (production reformats; landscape figures are discouraged); X1/E3: (b) acceptable because §2.2 already carries the procedure; E1: caption must stay self-sufficient for abbreviations. Consensus a+b+c.
- Applied: node spacing 10→5.5 mm (figure 197→188 mm tall), [p] float, height ≤ 0.72 \textheight, caption 9→4 lines (defines R/A, points to §2 and Table 2, keeps gamma footnote). Checked: page 8, caption complete.
- Checklist (Table 5): items finalised with an "observed in decision maps" column; §7 prose added (gaps are reporting, not method; checklist for both communities). Table line spacing reduced (etoolbox) so tables fit.
- R1: E2 M overflow → fixed; X1 m denominators for D4–D6 subset in caption → added; E3 m item 3 wording "or per-unit probability" → added; X2 A; E1 R1.
- R2: all A/R1 → accepted.

## 2026-12-07 — §6 rewritten around the methods-to-decision-map gap; floats placed in text (PI)
- Floats: all figures/tables [!htbp] → placed at first reference (Fig.1 p8, Table1 p9, Table2 p12, Fig.2 p18, Table3 p19, Table4 p20, Table5 p28) instead of the end.
- §6: framing paragraph (gap: methods exist, rarely reach decision maps); 6.1 radon→accident incl. within-accident Chernobyl→Fukushima transfer of exceedance maps, zone-vs-map confusion matrix → map-vs-independent-data; 6.2 accident→radon with coded evidence (corrections 11/20 vs 9/27; independent validation 8/20 vs 3/27); 6.3 spatial CV rare (1 each), independent survey data + probability design; 6.4 new "from methods papers to decision maps".
- R1: E1 R1 (6.4 overlaps §7 → keep 6.4 short, point to Table 5); E2 A; E3 m "no decision map used such a design" needs D6 subset denominator → acceptable as "none" (0/47) — leave; X1 A; X2 R1 (credit Chernobyl practice explicitly — done in 6.1).
- R2: all A/R1 → accepted.

## 2026-12-07 — §8 Limitations, outlook and conclusions, rounds 1–2
- New §8: 8.1 Limitations (sample size / null ≠ equivalence; D0 reliability; JER-heavy set 32/36 R, 7/22 A; 14 not retrieved incl. 3 former-Soviet; AI-assisted coding, pooled AI-only, D4–D6 unverified; reporting ≠ accuracy). 8.2 Outlook (early phase; revisions of lifting maps; ML and validation; repeat review in 5 years). 8.3 Conclusions.
- Methods pending "agreement table" → Table 4 reference.
- R1: E1 M no limitations section anywhere → added (required for a hypothesis-testing review); X1 m state that inconclusive ≠ equivalence → added; X2 m "several" former-Soviet → "three" (from retrieval log); E2 A; E3 A.
- R2: all A/R1 → accepted. Remaining PENDING: Chernobyl zoning source (§4.2), worked example (§4.4), Box 1, AI statement, GitHub/Zenodo.

## 2026-12-07 — AI statement, Chernobyl zoning source, §4.4 worked example
Round 1: E1 R2 (example must be flagged illustrative), E2 R2 (Elsevier template wording "in order to"), E3 R1, X1 R2 (define Φ; per-location vs area), X2 R1 (10% is a mean-ratio departure, used only as order of magnitude).
- Zoning: Kashparov et al. 2022 (DOI verified via doi.org). Abstract gives zone names and criteria (137Cs/90Sr density, annual dose) but no numeric kBq/m² values → numbers not stated in text.
- Worked example: σ=0.10 log-normal; P(wrong class) 0.17 at r=1.10, 0.31 at r=1.05; ≥5% bands 0.195–0.271 and 3.22–4.48 μSv/h; systematic-bias caveat.
Fixes applied. Round 2: E1 A, E2 A, E3 A, X1 R1 (optional: area fraction once Box 1 data exist), X2 A. Accepted.
Next: Box 1 (needs JAEA data), minor fixes (§2.4 AI-only pooled set, Table S3, X1 sensitivity line, Table 1 caption), CRediT, gamma coding, S1/S2.

## 2026-12-07 — Minor-fix bundle (§2.4 pooled sample, Table S3, X1 sensitivity, Table 1 caption)
- New search/pooled_analysis.py reproduces pooled_results.json (weights R 54/35, A 66/42; stratified bootstrap 4000, seed 20261206). Main K/B Δ 0.107 (0.023–0.208); D3=3 Δ 0.203 (0.051–0.360).
- X1 sensitivity (drop the single radon non-decision K/B): Δ 0.084 (0.016–0.169) → pooled_results_sens_dropRkb.json.
- Table S3 (search/make_tableS3.py, manuscript/supplementary.tex): 38 ineligible (R 19, A 19); no own map 29, out of scope 5, model-only 2, not peer-reviewed 2; all unanimous. Fixed manuscript claim "38 did not produce a map of their own" (overstated).
- §2.4 "Pooled sample" paragraph (2 AI coders + C3, two clarifications, no human verification). Table 1 caption states D0–D3 verified / D4–D6 descriptive.
Round 1: E1 R1, E2 R1, E3 R1 (order S3 by reason category), X1 A, X2 R2 ("77 maps" → records). Fixed. Round 2: all A. Accepted.
Next: CRediT (authors pending), Supplementary S1/S2 assembly, Box 1 (JAEA data), gamma coding (21 PDFs).

## 2026-12-07 — Supplementary S1/S2 assembly, CRediT draft, Box 1
- supplementary.pdf: S1 frozen codebook (pdfpages, unchanged), S1A amendments A1–A4 (pandoc from protocol/*.md), S2 search/screening/sampling (sources, strings, identification, pre-screen validation, streams), S3. Panel: E2 R1 (TOC), all A after fixes.
- CRediT draft in manuscript (pending author confirmation).
- Box 1: NRA emdb item 96 FY2011 (June–July 2011, n=2181, 1 m). NN/IDW/OK/RF; random vs 10 km blocked 5-fold; block bootstrap 2000.
  Blocked: R² OK .870 > RF .857 > IDW .838 > NN .774. mis@0.23 13–14% all (IDW lowest; no OK diff excludes 0). mis@3.8 OK 1.0% (FNR 11%) vs IDW 2.3% (25%).
  20 km sensitivity: R² order same; @0.23 OK best; @3.8 near-tie, FNR 55–74% all → ranking failure moves to the other threshold. Text revised to avoid a mechanism claim.
  Round 1: X1 R2 (block-size sensitivity), X2 R1 (decay note), E1 R1, E2 R1 (data attribution), E3 R1. Fixed. Round 2: X1 R1, others A.
- Gamma full texts: ScienceDirect via browser hit a bot check (not bypassed); Downloads has none of the 21 PIIs. OA retrieved: G19 (arXiv preprint version only). HAL (G18) behind an anti-bot page; G20/G21 OA but blocked from workspace. 20/21 still needed from the team.
- Fig 3 relayout (user): a full-height left (ratio 1.31:1, 190x118 mm), b short method labels, c same width as b; caption defines abbreviations.

## 2026-12-07 — Terrestrial gamma coding (21 JER records)
- Texts: 20 publisher PDFs (team, JER.zip) + g19 arXiv preprint. Blind RIDs Q01–Q21 (seed 20261208). C1, C2 independent; C3 on 13 records with any disagreement.
- AI–AI agreement (21): ELIG 21, D0 16, D1 17, D2 20, F1 17, D3 16.
- Final: 19 eligible (g14, g16 excluded: no spatial prediction). D0 decision 0; D2 C 7 / N 12 / K,B 0; D3 0:8 1:7 2:3 3:1 (g18). Three-way splits → PI: g13 D0 (process/other/dose), g03 F1 (C3 excluded g03 as legacy waste site; majority include).
- Fig 2 b/c: gamma row added; §5.3 paragraph; §2.4 and limitations mention gamma AI-only coding.
- Panel: X1 R1 (state AI-only), E3 A, X2 R1 (g03 is anthropogenic site contamination — note in S-table later), E1 A, E2 A.
- PI-level splits delegated by Ku to the panel (2026-12-07 23:13):
  - g13 D0: dose (X1 A, X2 A, E3 R1 "method comparison is secondary aim per 'In addition'"; E1/E2 A). Basis: stated aim = spatial risk distribution of AGDR; codebook "main purpose".
  - g03 F1: N (whole-map height comparison + ratio map, no contour/boundary comparison). Eligibility kept (codebook wording: ambient gamma dose-rate map qualifies); X2 flagged anthropogenic legacy site → text sentence with leave-one-out share (C 6/18).

## 2026-12-09 — Item 1: consistency bundle
Edits: abstract rewritten (234 words; Box 1 + gamma), highlights (≤83 chars), conclusions (gamma + Box 1), limitations (single 2011 demo dataset), §4.4↔Box 1 cross-ref, Box 1 near-threshold CIs (box1_near_ci.json; also corrected "10–19%" → "12–19%" at 3.8), Table 4 gamma AI–AI rows (agreement_gamma.py; D3 quadratic-weighted), CRediT pending removed (co-authors: no comments).
Round 1: X1 R2 — "best-R² interpolator was not the best classifier" overstates (at 0.23 no pairwise difference excluded 0; at 20 km 3.8 a tie) → reworded to "higher R² brought no detectable reduction in misclassification at 0.23"; highlight scoped to 0.23. E1 R1, E2 A, E3 A, X2 A.
Round 2: all A/R1 (X1 R1: keep the CI wording). Accepted.
Next: item 2 reference expansion.

## 2026-12-09 — Item 2: reference expansion (89 → 150)
- 61 new references, every DOI resolved via Crossref (title/author checked); memory-recalled DOIs that resolved to unrelated papers were discarded. Duplicates checked by DOI and title.
- Own work: added You et al. 2027 NET (EPD high-dose-rate correction) in §4.4; existing 6 own papers kept across §3–§6/Outlook (bae2025jer, choi2027ane, kang2026pne, kim2026jer, you2026rpc, you2027ari). Not added: dosimeter-assignment (personal dosimetry, off-topic), shielding/ARI/butyl rubber (unrelated).
- Placement: intro (ICRP 126/146, lifting orders, early RPA lognormal), §3 (national/European maps, geostat alternatives, verification of RPAs), §4.1–4.4 (Fukushima survey/trend, Chernobyl datasets, remediation, conversion coefficients, error propagation), §6 (contaminated-land exceedance/misclassification, accuracy assessment, spatial CV, adaptive sampling, design-based), Outlook.
Round 1: E3 R2 — three claim–citation mismatches (Kemski/Miles "moved from" overgeneralised; Facchinelli not geostatistical; Næsset is weighted κ, not moving away from κ) → fixed. X1 R1, X2 A, E1 A, E2 R1 (bibtex & escaping, Heuvelink as @book) → fixed.
Round 2: all A/R1. Accepted.

## 2026-12-09 — Item 3: JER guide compliance + PRISMA checklist (S4)
Guide read via Chrome (ScienceDirect). Requirements found: double-anonymized review (separate title page; anonymized manuscript/supplement), abstract ≤250, 1–7 keywords, highlights 3–5 ≤85 chars as separate file, graphical abstract encouraged (≥1328 px wide, readable at 13 cm), Harvard author–year references, Research data Option C (deposit + link at submission), funding statement required, CRediT, AI declaration, figures as separate files, LaTeX source + PDF.
Changes: elsarticle-harv (bst from CTAN) + \citep; ICRP as corporate author; all-caps author names fixed; anonymized/full builds via \ifanon (jermap_draft.pdf anonymized, jermap_full.pdf for co-authors); supplement anonymized (amendment approvals → "the corresponding author"); submission/ title_page, highlights, Figure_1–3; S4 PRISMA 2020 checklist + Page et al. 2021 cited (151 refs); §2.2 search sources corrected (OpenAlex + Scopus; Crossref was not a search source).
Round 1: E2 R2 (anonymization of supplement; separate files) → fixed; E1 R1 (search-source inconsistency MT vs S2) → fixed; X1 A; X2 A; E3 R1 (funding statement is a default — must be confirmed by authors).
Round 2: E1 A, E2 R1 (funding confirmation + data link pending), E3 R1, X1 A, X2 A. Accepted.
Next: item 4 graphical abstract + cover letter.

## 2026-12-09 — Item 4: graphical abstract + cover letter
GA (figs/graphical_abstract.py → .pdf/.png/.tif, 17×9 cm, 2008 px wide; checked at 13 cm): 4 panels — schematic threshold/wrong-class zone; what decision maps report (K/B and exceedance probability with Wilson CIs, Δ and verdict); Box 1 misclassification vs measured/threshold; 5-item checklist. All numbers read from repository files.
Rounds: v1 X (axes hidden behind panel boxes, headings overflow) → v2 R2 (text overflow p2/p4) → v3 R2 (Δ text collides with x-label) → v4 R1 (note overlaps curves) → v5 X1 R2 (CI method must match MT: Wilson, not Clopper–Pearson), X2 R1 ("near" undefined → "within 2×"), E1 R1 (unit on Box axis) → v6: all A/R1.
Cover letter (submission/cover_letter.tex): hypothesis-testing review per JER article-type text, findings, JER relevance (32/36 radon maps from JER), double-anonymized files, Option C data, AI declaration, PRISMA, no competing interests, no specific funding (confirmed by Ku 2026-12-09).
Panel: E1 A, E2 R1 (2 pages acceptable), E3 A, X1 A, X2 A.
Next: item 5 freeze → GitHub release → Zenodo DOI (Ku) → final full read.

## 2026-12-09 — Item 5: release, DOI, final read
- GitHub release v1.0.0 (by Ku); Zenodo version DOI 10.5281/zenodo.25009468, concept DOI 10.5281/zenodo.25009467; metadata verified via Zenodo API (3 creators, CC BY 4.0, v1.0.0).
- DOI inserted: full-version data statement, title page, CITATION.cff, README badge. Anonymized manuscript keeps "link withheld".
- Final checks: 0 pending markers, 0 undefined refs, 0 overfull boxes (emergencystretch); abstract numbers cross-checked against body; supplementary cross-references S1–S4 present.
- Panel final read: E1 A, E2 A (package complete for EM upload), E3 A, X1 A, X2 A. Ready to submit.
- Co-author package: jermap_submission_v1.0.0.zip (full + anonymized PDFs, title page, highlights, GA tif/pdf/png, Figures 1–3, supplement, cover letter, standalone LaTeX source).

## 2026-12-12 — Co-author corrections merged (v1.1.0)
- Source: "main_revised by myeongsik.tex" (M. Shin, J. Lee). Revision marks removed; edits accepted except deletion of bae2025jer (restored per corresponding author).
- Regulatory references without DOI kept as an exception (euratom2013, who2009radon, moe2024booklet, mext2011school).
- D3 post-hoc split (search/d3_type.csv, d3_type_sensitivity.py): all D3=3 R 11/36 vs A 3/22, Δ 0.17 (−0.06 to 0.35); model-based only R 6/36 vs A 3/22, Δ 0.03 (−0.19 to 0.21). Abstract, §5.3, limitation, conclusion, Fig 2 caption, GA panel 2, cover letter updated. Upper bound corrected 0.36→0.35 (double rounding).
- 3.8 µSv/h row: derivation from 20 mSv/y stated (20000/(365×14.4)=3.80).
- Table renumbering propagated to S4 PRISMA checklist and supplementary template.
- Data DOI switched to concept DOI 10.5281/zenodo.25009467; CITATION.cff/.zenodo.json → 1.1.0.
- No author list or CRediT change found in co-author files.
- Panel v3 re-evaluation: E1 A, E2 R1, E3 A, X1 R1, X2 A → consensus: ready once GitHub release v1.1.0 is made (Zenodo new version) before submission.
- Zenodo v1.1.0 version DOI 10.5281/zenodo.25110156 (released 2026-12-12); manuscript cites concept DOI 25009467.
- 2026-12-12: cover letter addressed to EiC and AE Landsberger; prior proposal (28 Nov) and AE reply (30 Nov) cited; article type/continuous pagination noted.

## 2026-12-13 — Final author list
- Authors: J. Lee (CBRN Defense Command; SNU Nuclear Engineering), M. Shin, J. Park, S. Lee, Y. Lee, K. Kang* (CDRI). Equal-contribution note removed. main.tex, CRediT, CITATION.cff, .zenodo.json (1.1.1), README synced. Cover letter (Landsberger version) restored over co-author upload.
- Zenodo v1.1.1 version DOI 10.5281/zenodo.25142479 (2026-12-13).

# 투고 완료 · 2026-12-13 13:26 KST
- JER, Review Article, Elsevier new submission service. Authors 6 (Lee J., Shin M., Park J., Lee S., Lee Y., Kang K.*).
- Files: highlights.docx, abstract.docx, anonymized PDF, title page docx, anonymized LaTeX source zip, GA, Figs 1-3, supplementary. Classifications: Radon, Cesium, Radiation Accident, GIS, Modelling. Data link: Zenodo concept DOI 10.5281/zenodo.25009467.
- Manuscript number: pending (confirmation e-mail).

# 2026-12-14
- JENVRAD-D-26-01127 desk-rejected by EiC Sheppard (no comments; auto-assigned to Sheppard, not AE Landsberger; cover letter slot absent in new system).
- Reply sent to Landsberger (cc Sheppard) in the 30 Nov proposal thread asking for reconsideration under Landsberger; submitted PDF attached. Hold Elsevier transfer offer until reply.

# 2026-12-21 R1 (minor revision, editor: figure fonts)
- Decision 2026-12-20 (Landsberger): minor revision, due 2027-01-10; rejection rescinded 12/14.
- All figures redrawn for 190 mm width, min text 9 pt (8 pt in review PDF at 155-168 mm). Former Fig 2 split into Fig 2 (forest) and Fig 3 (D2/D3); Box 1 now Fig 4. Citations, captions, S4 checklist updated. Single-spaced captions.
- Response to editor, marked version (manual colour marks; latexdiff not used), anonymized source zip, Overleaf update.
- 2026-12-21 07:28 KST: R1 submitted (JENVRAD-D-26-01127R1). EM build checked: unmarked/marked text identical to local PDFs, 0 unresolved citations, 0 author strings, 4 figures embedded. Figure item filenames in EM not verified from the build PDF.

# 2026-12-21 ACCEPTED
- JENVRAD-D-26-01127R1 accepted by AE Landsberger (2026-12-21 21:52 KST), no further comments. Production ref JENR_108273. Next: publishing agreement, proofs; then add article DOI to README/CITATION.cff and Zenodo.
