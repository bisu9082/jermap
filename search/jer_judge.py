# JER abstract-level eligibility (Y/N/U) and provisional D0 (dec/dec?/dose/trend/proc/oth); X1 = R,G ; X2 = A
J = {}
def put(s):
    for tok in s.split():
        i, e, d = tok.split(":")
        J[int(i)] = (e, d)
put("1:N:- 2:Y:proc 3:N:- 4:Y:proc 5:N:- 6:N:- 7:Y:proc 8:Y:proc 9:Y:proc 10:N:- 11:N:- 12:Y:proc 13:N:- 14:N:- 15:U:proc 16:N:- 17:Y:trend 18:N:- 19:N:- 20:N:-")
put("21:N:- 22:N:- 23:N:- 24:U:proc 25:N:- 26:Y:trend 27:Y:proc 28:Y:trend 29:N:- 30:Y:dec? 31:Y:proc 32:Y:oth 33:N:- 34:U:proc 35:N:- 36:U:trend 37:Y:proc 38:N:- 39:Y:proc 40:U:oth")
put("41:U:proc 42:Y:dose 43:N:- 44:Y:proc 45:Y:dec? 46:N:- 47:N:- 48:U:dec? 49:Y:oth 50:N:- 51:N:- 52:N:- 53:N:- 54:Y:trend 55:N:dup 56:U:oth 57:N:- 58:Y:trend 59:N:dup 60:N:-")
put("61:N:- 62:N:- 63:Y:proc 64:Y:trend 65:Y:oth 66:N:- 67:U:trend 68:N:- 69:Y:dose 70:Y:oth 71:N:- 72:U:trend 73:N:- 74:Y:oth 75:N:- 76:U:proc 77:Y:dec 78:U:proc 79:N:- 80:Y:proc")
put("81:Y:trend 82:N:- 83:N:- 84:N:- 85:Y:dec?")
put("86:N:- 87:Y:dec? 88:N:- 89:Y:trend 90:N:- 91:Y:proc 92:Y:dec? 93:Y:dec 94:N:- 95:N:-")
put("96:U:dose 97:N:- 98:U:oth 99:Y:dose 100:Y:dose 101:U:dose 102:Y:dose 103:N:- 104:Y:dose 105:Y:oth 106:Y:oth 107:Y:oth 108:Y:oth 109:Y:oth 110:Y:dose")
put("111:Y:oth 112:N:- 113:Y:dose 114:U:oth 115:N:- 116:N:- 117:Y:dose 118:Y:oth 119:Y:dose 120:Y:oth 121:Y:oth")
put("122:U:dose 123:Y:proc 124:Y:dec? 125:N:- 126:N:- 127:N:- 128:U:dose 129:Y:dec 130:U:proc")
put("131:N:- 132:N:- 133:Y:dec? 134:Y:proc 135:Y:proc 136:U:dec? 137:Y:proc 138:N:- 139:U:oth 140:Y:oth 141:N:- 142:Y:dec 143:Y:dec? 144:Y:dec? 145:Y:proc")
put("146:N:- 147:Y:dec 148:Y:proc 149:Y:oth 150:N:- 151:Y:oth 152:N:- 153:U:oth 154:N:- 155:N:- 156:Y:proc 157:Y:dec? 158:Y:dec 159:U:oth 160:Y:oth")
put("161:N:- 162:N:- 163:Y:dec? 164:Y:dec 165:N:- 166:Y:dec 167:Y:proc 168:Y:dec 169:N:- 170:Y:proc 171:N:- 172:U:oth 173:Y:oth 174:Y:proc 175:U:proc")
put("176:N:- 177:N:- 178:Y:dec 179:Y:dec 180:U:oth 181:N:- 182:Y:proc 183:Y:dec? 184:U:proc 185:Y:oth")
put("186:Y:dec? 187:Y:dec? 188:Y:dec 189:N:- 190:Y:dec 191:N:- 192:Y:dec? 193:U:oth 194:U:oth 195:Y:proc 196:U:oth 197:N:- 198:Y:proc 199:U:oth 200:Y:dec")
put("201:N:- 202:N:- 203:Y:oth 204:N:- 205:Y:dec 206:N:- 207:Y:dec? 208:U:dose 209:Y:oth 210:Y:dose 211:Y:dec? 212:N:- 213:Y:oth 214:U:oth 215:N:-")
put("216:N:- 217:Y:dec? 218:Y:dec 219:Y:dec? 220:Y:trend 221:N:- 222:Y:dec 223:Y:dec 224:Y:dec? 225:Y:dec 226:U:proc 227:Y:dose 228:N:- 229:Y:oth 230:N:-")
put("231:Y:proc 232:Y:dec 233:N:- 234:N:- 235:U:oth 236:Y:dec? 237:U:oth 238:Y:dec? 239:U:oth 240:N:-")

if __name__ == "__main__":
    import json, csv, collections
    P = json.load(open("jer_pool.json"))
    assert len(J) == len(P) == 240, (len(J), len(P))
    rows = []
    for x in P:
        e, d = J[x["jid"]]
        rows.append(dict(jid=x["jid"], doi=x["doi"], year=x["year"], community=x["community"],
                         sub=x.get("sub") or "", elig=e, d0_prov=d))
    with open("jer_eligibility_d0.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    def grp(r):
        return r["community"] + ("-" + r["sub"] if r["community"] == "A" and r["sub"] else "")
    T = collections.defaultdict(collections.Counter)
    for r in rows:
        T[grp(r)][r["elig"]] += 1
        if r["elig"] in "YU": T[grp(r)]["d0:" + r["d0_prov"] + ("" if r["elig"] == "Y" else "(U)")] += 1
    for g in sorted(T):
        print(g, dict(sorted(T[g].items())))
    for c in "RGA":
        sub = [r for r in rows if r["community"] == c]
        dec = sum(r["elig"] == "Y" and r["d0_prov"] == "dec" for r in sub)
        decq = sum(r["elig"] in "YU" and r["d0_prov"] == "dec?" for r in sub)
        print(f"{c}: n={len(sub)} eligY={sum(r['elig']=='Y' for r in sub)} U={sum(r['elig']=='U' for r in sub)} dec={dec} dec?={decq} -> range {dec}-{dec+decq}")
