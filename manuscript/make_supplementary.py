import csv,re
rows=list(csv.DictReader(open('../search/tableS3_pooled_ineligible.csv',encoding='utf-8')))
def esc(s):
    s=s.replace('&','\\&').replace('%','\\%').replace('_','\\_').replace('#','\\#')
    return re.sub(r'\b(222|137|134|90)(Rn|Cs|Sr)\b',r'$^{\1}$\2',s)
body=[f"{r['rid']} & {r['community']} & {r['year']} & {esc(r['title'])} & {r['reason']}{(' ('+r['detail']+')') if r['detail'] else ''} & \\url{{{r['doi']}}} \\\\" for r in rows]
tex=open('supplementary_template.tex').read().replace('%%ROWS%%','\n'.join(body))
open('supplementary.tex','w').write(tex)
