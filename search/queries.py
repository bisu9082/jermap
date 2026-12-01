import json,subprocess,urllib.parse,sys
Q={
 "R":'radon AND (map OR mapping OR "priority area" OR "priority areas" OR "prone area" OR "prone areas" OR "radon potential" OR "hazard index")',
 "G":'("terrestrial gamma" OR "gamma dose rate" OR "ambient dose rate" OR "absorbed dose rate in air" OR "external dose rate") AND (map OR mapping) AND NOT (Fukushima OR Chernobyl OR Chornobyl)',
 "A":'(Fukushima OR Chernobyl OR Chornobyl) AND (caesium OR cesium OR radiocesium OR radiocaesium OR "dose rate" OR "137Cs") AND (map OR mapping OR interpolation OR kriging OR "spatial distribution")',
}
F="from_publication_date:1990-01-01,to_publication_date:2026-12-31,type:article"
def count(q,extra=""):
    u="https://api.openalex.org/works?filter="+F+extra+",title_and_abstract.search:"+urllib.parse.quote(q)+"&per_page=1"
    d=json.loads(subprocess.run(["curl","-s","-m","40",u],capture_output=True,text=True).stdout); return d["meta"]["count"]
json.dump(Q,open("search_strings.json","w"),indent=1)
for k,q in Q.items():
    print(k,"total",count(q),"| JER",count(q,",primary_location.source.id:S76547072"))
