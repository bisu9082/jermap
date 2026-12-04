import csv,random
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
S='/home/claude/jermap/search/'
def rd(f): return list(csv.DictReader(open(S+f,encoding='utf-8-sig')))
cand={r['no']:r for r in rd('fulltext_candidates.csv')}
ft=[r for r in rd('fulltext_d0.csv') if r['d0_fulltext']!='NOTRETRIEVED']
sl={r['no']:r for r in rd('sensitivity_fulltext_list.csv')} if True else {}
sd=[r for r in rd('sensitivity_fulltext_d0.csv') if r['d0_fulltext']!='NOTRETRIEVED']
jl={r['no']:r for r in rd('jer_fulltext_d0_list.csv')}
jd=rd('jer_fulltext_d0_results.csv')
cod={r['study_id']:r for r in rd('coding_firstpass_decision.csv')}
import json; SM=json.load(open('/home/claude/fulltext/S_meta.json'))
frame=[]
def add(sid,title,year,jr,com,loc,d0):
  inc= sid in cod and cod[sid]['elig_final']=='INCLUDE'
  frame.append(dict(sid=sid,title=title,year=year,journal=jr,com=com,loc=loc,d0=d0,stratum='D' if inc else 'O'))
for r in ft:
  c=cand[r['no']]; add(r['no'],c['title'],c['year'],c['journal'],'A' if r['community'] in('A','사고') else 'R','구글드라이브 전문 폴더(이지희 정리) / '+c['pdf_filename'],r['d0_fulltext'])
for r in sd:
  n=int(r['no'][1:]); m=dict(sl[str(n)]); m['journal']=SM[str(n)]['journal']
  loc='jermap_S 폴더 / s04 — PDF가 S03과 중복, 구박사에게 텍스트 요청' if r['no']=='S04' else f'jermap_S 폴더 / s{n:02d}.pdf'
  add(r['no'],m.get('title',''),m.get('year',''),m.get('journal',''),'A' if 'A' in r['set'] else 'R',loc,r['d0_fulltext'])
for r in jd:
  m=jl[r['no']]; n=int(r['no'][1:])
  add(r['no'],m['title'],r['year'],'Journal of Environmental Radioactivity','A' if r['community']=='사고' else 'R',f'jermap_J 폴더 / {"J" if n<20 else "j"}{n:02d}.pdf',r['d0_fulltext'])
from collections import Counter
print(len(frame),Counter((f['stratum'],f['com']) for f in frame))
rng=random.Random(2026120502)
samp=[]
for st,k in (('D',14),('O',25)):
  pool=[f for f in frame if f['stratum']==st]
  # proportional by community
  na=sum(f['com']=='A' for f in pool); ka=round(k*na/len(pool))
  for com,kk in (('A',ka),('R',k-ka)):
    p=sorted([f for f in pool if f['com']==com],key=lambda f:f['sid'])
    samp+=rng.sample(p,kk)
rng.shuffle(samp)
for i,f in enumerate(samp,1): f['vid']=f'V{i:02d}'
print(Counter((f['stratum'],f['com']) for f in samp))
with open(S+'verification_trackA_key.csv','w',encoding='utf-8-sig',newline='') as fh:
  w=csv.writer(fh); w.writerow(['vid','study_id','stratum','community','seed'])
  for f in samp: w.writerow([f['vid'],f['sid'],f['stratum'],f['com'],2026120502])
# Track B
fr={f['sid']:f for f in frame}
B=[]
def b(cat,sid,who,check):
  f=fr.get(sid); c=cod.get(sid,{})
  fp=f"D0={f['d0'] if f else ''}" + (f"; D1={c['D1_threshold']} D2={c['D2_metric']} F1={c['F1_contour']} D3={c['D3_uncert']}" if c else '')
  B.append([cat,sid,f['title'] if f else '',f['loc'] if f else '',fp,check,who])
for s in ['8','20','21','24','25','28','43']:
  b('B1 K/B 확인',s,'이지희 (이해상충)' if s=='8' else '구박사','명시된 기준값에서 분류 오차(오분류율·혼동행렬·민감도/특이도·κ·오배정 면적)를 정량 보고했나? 아니면 D2를 C 또는 N으로 하향')
for s,n in [('12','1차 제외: 지도 없음(사무실 지역 비율 모델)'),('46','1차 제외: 활동 보고서, 지도 부수적'),('69','1차 제외: 토양침식 지도, 오염지도 아님'),
  ('45','총설인지, 자체 지도 있는지'),('48','방법 논문; 지도 산출물 있는지'),('57','적격 + D3=3 맞는지(초과 위험이 제품 기준)'),('58','분산모델 기반 지도도 포함 대상인지'),
  ('33','건축규정 효과 평가 — 지도 연구인지'),('63','제염 선량 측정법 — 지도 연구 아님(1차 부적격)'),('S29','해양·연안 — 코드북상 제외'),('S35','대기 침적 모델링 — 적격 여부'),
  ('S36','비행선 간격·Kappa — 사고 후 맥락인지'),('J70','규제 비교 분석 — 지도 연구 아님(1차 부적격)')]:
  b('B2 적격성',s,'구박사',n)
for r in ft:
  if r['flag']=='flag': b('B3 D0 경계',r['no'],'구박사','결정 용도 진술이 있는지 (1차 비결정)')
for r in sd:
  if r['flag']=='flag': b('B3 D0 경계',r['no'],'구박사',r['note'])
ko={'J14':'대책 수립의 기초정보 제공 목적 (1차 결정지도)','J15':'효과적 대책용 지도 (1차 결정지도)','J22':'귀환·제염 계획 지원 "help inform" (1차 결정지도)',
'J26':'토양 적합성 규정 언급 (1차 비결정)','J29':'제염 계획 일반 언급 (1차 비결정)','J34':'고라돈 지역 권고 (1차 비결정)','J40':'Tellus 시범 (1차 비결정)',
'J46':'RPA 식별 가능 (1차 결정지도)','J47':'초과확률 지도, 용도 미기재 (1차 비결정)','J50':'규제·저감 필요성 (1차 결정지도)','J51':'RPA 부각 (1차 결정지도)',
'J54':'"유용할 수 있음" 유보 (1차 비결정)','J56':'서론에만 RPA (1차 비결정)','J57':'국가 GRP 지도 입력 (1차 비결정)','J66':'저감 권고 (1차 비결정)',
'J68':'RPA 예비 식별 (1차 결정지도)','J69':'고위험 구역 정의 (1차 결정지도)'}
for r in jd:
  if r['flag']: b('B3 D0 경계',r['no'],'구박사',ko.get(r['no'],r['note']))
print('B',len(B),Counter(x[0] for x in B))

# ---- assignment
P=['신명식','이지희']
rng2=random.Random(2026120503)
who={}
grp={}
for f in sorted(samp,key=lambda f:f['vid']): grp.setdefault((f['stratum'],f['com']),[]).append(f)
turn=0
for k in sorted(grp):
  L=grp[k]; rng2.shuffle(L)
  for f in L: who[f['sid']]=P[turn%2]; turn+=1
cnt={p:0 for p in P}
for x in B:
  sid=x[1]
  if sid=='8': x[6]='이지희'
  elif sid in who: x[6]=who[sid]
  else: x[6]=None
for x in B:
  if x[6]: cnt[x[6]]+=1
for cat in ['B1 K/B 확인','B2 적격성','B3 D0 경계']:
  for x in B:
    if x[0]==cat and not x[6]:
      p=min(P,key=lambda p:cnt[p]); x[6]=p; cnt[p]+=1
print('A',{p:sum(1 for v in who.values() if v==p) for p in P},'B',cnt)
with open(S+'verification_assignment.csv','w',encoding='utf-8-sig',newline='') as fh:
  w=csv.writer(fh); w.writerow(['track','id','verifier'])
  for f in samp: w.writerow(['A',f['vid'],who[f['sid']]])
  for x in B: w.writerow(['B',x[1],x[6]])

TAG={'신명식':'Shin','이지희':'Lee'}
ALL_B=B; ALL_S=samp
for PERSON in P:
  samp=[f for f in ALL_S if who[f['sid']]==PERSON]
  B=[x for x in ALL_B if x[6]==PERSON]
  wb=Workbook(); g=wb.active; g.title='안내'
  F=Font(name='Arial',size=10); BF=Font(name='Arial',size=10,bold=True); H=Font(name='Arial',size=10,bold=True,color='FFFFFF')
  HF=PatternFill('solid',fgColor='305496'); IN=PatternFill('solid',fgColor='FFF2CC'); th=Side(style='thin',color='BFBFBF'); bd=Border(left=th,right=th,top=th,bottom=th)
  lines=[(f'jermap 사람 검증 시트 — 검증자 {PERSON} (D0–D3, 코드북 S1 v2.0)',True),('',False),
  (f'트랙 A (블라인드, κ 계산용) — 담당 {len(samp)}편 (전체 무작위 20% 39편을 2인 분담)',True),
  ('• 전문 D0 판정 192편에서 층화 무작위 추출 (seed 2026120502). 1차 판정은 이 시트에 없음',False),('• 트랙 A 끝날 때까지 메일로 받은 S01–S40·J01–J70 엑셀 목록과 GitHub 저장소는 보지 말 것 (1차 판정이 들어 있음). 다른 검증자와 판정 상의하지 말 것',False),
  ('• 순서: D0 판정 → 결정지도(decision)로 판정한 경우에만 D1, D2, F1, D3 입력. 노란 칸만 입력',False),
  ('• 근거 쪽수와 짧은 인용(한두 문장)을 적어 두면 불일치 해소 때 바로 씀. 애매하면 "애매"에 Y',False),
  ('',False),('트랙 B (확정 검토, κ 미포함)',True),
  (f'• 담당 {len(B)}건: '+', '.join(f"{c} {sum(1 for x in B if x[0]==c)}" for c in ['B1 K/B 확인','B2 적격성','B3 D0 경계'] if any(x[0]==c for x in B)),False),('• B1은 1차 결과(분류 오차 보고 비율)의 분자라 가장 먼저. 1차 코드를 보면서 최종 코드를 확정',False),
  ('• 순서: B1 → 트랙 A 전부 → B2·B3. 트랙 A와 B에 같이 있는 논문은 트랙 A를 먼저 끝낸 뒤 B에서 확정',False),('',False),
  ('판정 기준',True),
  ('D0  decision = 저자가 지도를 지정·구획·우선순위·해제·제염에 쓴다/쓰려 한다고 밝힘. 기준값 숫자만으로는 아님. dose 선량평가 / trend 시간변화 / process 이동·재분포·인벤토리 / other / 부적격',False),
  ('D1  0 기준 언급 없음 · 1 결정 언급, 숫자 없음 · 2 수치+단위',False),
  ('D2  N 없음 · C 연속지표만(R², RMSE, 상관, 플랫폼 일치) · K 분류오차만 · B 둘 다. K = 명시 기준값에서 정량 분류오차(오분류율, 혼동행렬, 민감도·특이도, 등급 κ, IoU, 오배정 면적). 구획 지도나 등치선 정성 비교는 K 아님',False),
  ('F1  분류 오차율 없이 지도 간 등치선/경계만 비교했으면 Y (D2에는 영향 없음)',False),
  ('D3  0 없음 · 1 전체 지표만 · 2 지점별 불확도 지도(크리깅 분산, 사후 SD, 예측구간) · 3 초과확률 지도/단위별 초과확률',False),
  ('',False),('PDF 위치',True),('• PDF 위치 열 참고: 구글드라이브 전문 폴더(이지희 정리), jermap_S 폴더, jermap_J 폴더',False),
  ('• 이 시트와 PDF는 외부 공유 금지',False),('• 다 끝나면 파일 그대로 구박사에게 회신. 불일치 최종 결정은 구박사가 함',False)]
  for i,(t,bo) in enumerate(lines,1):
    c=g.cell(i,1,t); c.font=Font(name='Arial',size=12 if i==1 else 10,bold=bo); c.alignment=Alignment(wrap_text=True,vertical='top')
  g.column_dimensions['A'].width=130
  # progress
  g['C1']='진행 현황'; g['C1'].font=BF
  prog=[('트랙 A D0 입력',"=COUNTA('트랙A_블라인드'!F2:F%d)"%(len(samp)+1),len(samp)),('트랙 B 확정 입력',"=COUNTA('트랙B_확정'!H2:H%d)"%(len(B)+1),len(B))]
  for i,(t,fm,tot) in enumerate(prog,2):
    g.cell(i,3,t).font=F; g.cell(i,4,fm).font=F; g.cell(i,5,'/ %d'%tot).font=F
  g.column_dimensions['C'].width=18
  a=wb.create_sheet('트랙A_블라인드')
  hdr=['검증번호','제목','연도','학술지','PDF 위치','D0','근거 쪽','근거 인용','애매','D1','D1 값·단위','D2','F1','D3','비고']
  a.append(hdr)
  for f in samp: a.append([f['vid'],f['title'],int(f['year']) if str(f['year']).isdigit() else f['year'],f['journal'],f['loc']]+['']*10)
  widths=[9,55,7,22,34,11,8,40,7,6,16,6,6,6,24]
  for i,w in enumerate(widths): a.column_dimensions[chr(65+i)].width=w
  for c in a[1]: c.font=H; c.fill=HF; c.alignment=Alignment(horizontal='center',wrap_text=True); c.border=bd
  for row in a.iter_rows(min_row=2):
    for c in row:
      c.font=F; c.border=bd; c.alignment=Alignment(vertical='top',wrap_text=c.column in(2,5,8,15))
      if c.column>=6: c.fill=IN
  def dv(ws,lst,rng):
    v=DataValidation(type='list',formula1='"%s"'%lst,allow_blank=True); ws.add_data_validation(v); v.add(rng)
  n=len(samp)+1
  dv(a,'decision,dose,trend,process,other,부적격',f'F2:F{n}'); dv(a,'Y',f'I2:I{n}'); dv(a,'0,1,2',f'J2:J{n}')
  dv(a,'N,C,K,B',f'L2:L{n}'); dv(a,'Y,N',f'M2:M{n}'); dv(a,'0,1,2,3',f'N2:N{n}')
  a.freeze_panes='C2'
  bs=wb.create_sheet('트랙B_확정')
  bs.append(['구분','ID','제목','PDF 위치','1차 코드','확인할 것','판정자','확정 D0','확정 D1','확정 D2','확정 F1','확정 D3','적격','근거 쪽·인용','비고'])
  for x in B: bs.append(x+['']*8)
  for i,w in enumerate([13,6,50,32,30,46,14,10,7,7,7,7,8,36,20]): bs.column_dimensions[chr(65+i)].width=w
  for c in bs[1]: c.font=H; c.fill=HF; c.alignment=Alignment(horizontal='center',wrap_text=True); c.border=bd
  for row in bs.iter_rows(min_row=2):
    for c in row:
      c.font=F; c.border=bd; c.alignment=Alignment(vertical='top',wrap_text=c.column in(3,4,5,6,14,15))
      if c.column>=8: c.fill=IN
  m=len(B)+1
  dv(bs,'decision,dose,trend,process,other',f'H2:H{m}'); dv(bs,'0,1,2',f'I2:I{m}'); dv(bs,'N,C,K,B',f'J2:J{m}')
  dv(bs,'Y,N',f'K2:K{m}'); dv(bs,'0,1,2,3',f'L2:L{m}'); dv(bs,'포함,제외',f'M2:M{m}')
  bs.freeze_panes='C2'; bs.auto_filter.ref=f'A1:O{m}'
  wb.save(f'/mnt/user-data/outputs/jermap_verification_{TAG[PERSON]}.xlsx')
  print([ (f['vid'],f['sid']) for f in samp][:5])
  
