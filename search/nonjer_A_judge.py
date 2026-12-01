J = {}
def put(s):
    for tok in s.split():
        i, e, d = tok.split(":"); J[int(i)] = (e, d)
put("1:U:oth 2:Y:oth 3:N:- 4:Y:oth 5:Y:proc 6:Y:proc 7:Y:trend 8:U:oth 9:Y:oth 10:N:- 11:Y:oth 12:Y:dec? 13:U:oth 14:N:- 15:U:dec?")
put("16:Y:proc 17:N:- 18:U:proc 19:U:dose 20:N:- 21:N:- 22:Y:oth 23:N:- 24:Y:proc 25:U:oth 26:Y:dec? 27:Y:proc 28:N:- 29:U:oth 30:Y:dec?")
put("31:N:- 32:Y:oth 33:N:- 34:U:dose 35:N:- 36:N:- 37:N:- 38:U:proc 39:N:- 40:Y:proc 41:Y:proc 42:Y:proc 43:N:- 44:U:dec? 45:Y:dec")
put("46:U:oth 47:N:- 48:N:- 49:N:- 50:Y:dec 51:Y:proc 52:N:- 53:N:- 54:Y:dec? 55:N:- 56:N:- 57:N:- 58:U:oth 59:Y:proc 60:N:-")
put("61:Y:dec? 62:U:dec? 63:Y:proc 64:U:trend 65:Y:oth 66:Y:oth 67:N:- 68:Y:proc 69:Y:oth 70:Y:proc")
put("90:Y:oth 91:Y:oth 92:N:- 93:N:- 94:N:- 95:Y:oth 96:Y:trend 97:Y:oth 98:Y:dec?")
put("71:U:proc 72:U:dec? 73:Y:proc 74:N:- 75:N:- 76:N:- 77:Y:proc 78:U:oth 79:Y:oth 80:Y:proc 81:N:- 82:N:- 83:N:- 84:Y:trend 85:Y:proc 86:Y:oth 87:N:- 88:U:proc 89:N:-")
put("99:U:trend 100:N:- 101:N:- 102:Y:proc 103:N:- 104:U:dec? 105:Y:oth 106:Y:proc 107:Y:proc 108:N:- 109:N:- 110:U:oth 111:Y:trend 112:Y:oth 113:N:- 114:Y:oth")
put("115:Y:proc 116:U:oth 117:N:- 118:N:- 119:U:oth 120:N:- 121:N:- 122:N:- 123:N:- 124:N:- 125:N:- 126:Y:oth 127:Y:oth 128:Y:proc 129:Y:oth 130:U:oth")
put("131:U:oth 132:N:- 133:N:dup 134:N:- 135:U:oth 136:U:oth 137:U:oth 138:Y:oth 139:N:- 140:N:- 141:U:oth 142:N:- 143:Y:dose 144:U:oth 145:U:oth 146:N:-")
put("147:U:oth 148:Y:proc 149:N:- 150:Y:oth 151:U:dose 152:N:- 153:N:dup 154:N:- 155:Y:oth 156:N:- 157:N:- 158:U:proc 159:Y:dec 160:Y:proc 161:U:dec? 162:N:-")
put("163:N:- 164:U:oth 165:N:- 166:Y:proc 167:Y:trend 168:Y:dec 169:Y:proc 170:N:- 171:Y:dec? 172:N:- 173:N:- 174:U:proc 175:N:- 176:U:proc 177:U:oth 178:Y:dec?")
put("179:N:- 180:U:oth 181:N:- 182:Y:oth 183:Y:proc 184:N:- 185:N:- 186:N:- 187:U:trend 188:U:trend 189:U:dose 190:N:- 191:N:- 192:N:dup 193:U:dec? 194:Y:dec")
put("195:N:- 196:N:- 197:U:oth 198:N:dup 199:U:proc 200:N:- 201:U:trend 202:U:dec 203:N:- 204:N:- 205:N:- 206:U:oth 207:N:- 208:Y:proc 209:Y:proc 210:N:-")
put("211:Y:proc 212:U:proc 213:Y:trend 214:N:- 215:Y:trend 216:Y:proc 217:Y:oth 218:U:proc 219:Y:oth 220:N:- 221:N:- 222:N:- 223:U:proc 224:Y:dec 225:U:oth 226:N:-")
put("227:U:trend 228:N:- 229:Y:proc 230:N:- 231:U:oth 232:N:- 233:Y:proc 234:U:dose 235:N:- 236:U:proc 237:U:oth 238:N:- 239:N:- 240:N:- 241:U:proc 242:N:-")
put("243:Y:dec? 244:Y:dose 245:N:- 246:U:oth 247:U:trend 248:N:- 249:Y:oth 250:U:proc 251:Y:proc 252:N:- 253:U:proc 254:Y:oth 255:U:oth 256:Y:dec 257:U:trend 258:N:-")
put("259:N:- 260:N:- 261:U:dose 262:N:- 263:Y:dose 264:Y:proc 265:N:- 266:U:proc 267:Y:dec? 268:N:- 269:N:- 270:U:proc 271:U:oth 272:Y:dec 273:Y:proc 274:Y:proc")
put("275:N:- 276:U:oth 277:U:oth 278:N:- 279:Y:proc 280:Y:proc 281:U:oth 282:N:- 283:N:- 284:Y:trend 285:Y:oth 286:Y:trend 287:Y:trend 288:N:- 289:N:- 290:Y:oth")
put("291:U:trend 292:N:- 293:N:- 294:Y:dec? 295:Y:oth 296:N:- 297:N:- 298:N:- 299:N:- 300:N:- 301:U:oth 302:Y:proc 303:N:- 304:Y:dec 305:Y:proc 306:U:dec?")
put("307:U:oth 308:U:oth 309:Y:proc 310:N:- 311:N:- 312:N:- 313:N:- 314:N:- 315:N:- 316:Y:oth 317:Y:proc 318:U:oth 319:U:trend 320:N:- 321:N:- 322:N:-")
put("323:U:dose 324:Y:dec? 325:N:- 326:N:- 327:U:proc 328:U:proc 329:U:oth 330:N:- 331:U:oth 332:N:- 333:U:dose 334:Y:proc 335:N:- 336:N:- 337:N:- 338:N:- 339:N:- 340:U:trend")
put("341:N:- 342:Y:oth 343:N:- 344:Y:oth 345:Y:dose 346:Y:trend 347:Y:dose 348:N:- 349:N:- 350:N:- 351:N:- 352:N:- 353:N:- 354:Y:oth 355:Y:dec 356:N:-")
put("357:Y:proc 358:N:- 359:N:- 360:Y:proc 361:U:oth 362:Y:proc 363:N:- 364:U:oth 365:N:- 366:Y:proc 367:Y:oth 368:U:oth 369:U:proc 370:Y:trend 371:Y:oth 372:Y:dec")

if __name__ == "__main__":
    import json, csv, collections
    P = json.load(open("nonjer_A_pool.json"))
    assert len(J) == len(P) == 372, (len(J), len(P))
    rows = [dict(aid=x["aid"], doi=x["doi"], year=x["year"], sub=x["sub"], has_abstract=x["has_abstract"],
                 elig=J[x["aid"]][0], d0_prov=J[x["aid"]][1]) for x in P]
    with open("nonjer_A_eligibility_d0.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    for s in ["FK", "CH", "OT", "ALL"]:
        sub = [r for r in rows if s == "ALL" or r["sub"] == s]
        c = collections.Counter(r["elig"] for r in sub)
        dec = [r["aid"] for r in sub if r["d0_prov"] == "dec"]
        decq = [r["aid"] for r in sub if r["d0_prov"] == "dec?"]
        print(s, len(sub), dict(c), "dec", len(dec), dec, "dec?", len(decq), decq)
