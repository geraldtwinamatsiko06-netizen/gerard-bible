#!/usr/bin/env python3
"""Creates bible-en.json (the whole King James Bible) so it is built into the app.
Run ONCE on a computer with internet:   python make_bible.py
Or, if you already downloaded a Bible JSON file:   python make_bible.py yourfile.json
Then put bible-en.json in the same folder as index.html and upload everything."""
import json,sys,time,urllib.request,urllib.parse
T="Genesis:50,Exodus:40,Leviticus:27,Numbers:36,Deuteronomy:34,Joshua:24,Judges:21,Ruth:4,1 Samuel:31,2 Samuel:24,1 Kings:22,2 Kings:25,1 Chronicles:29,2 Chronicles:36,Ezra:10,Nehemiah:13,Esther:10,Job:42,Psalms:150,Proverbs:31,Ecclesiastes:12,Song of Solomon:8,Isaiah:66,Jeremiah:52,Lamentations:5,Ezekiel:48,Daniel:12,Hosea:14,Joel:3,Amos:9,Obadiah:1,Jonah:4,Micah:7,Nahum:3,Habakkuk:3,Zephaniah:3,Haggai:2,Zechariah:14,Malachi:4|Matthew:28,Mark:16,Luke:24,John:21,Acts:28,Romans:16,1 Corinthians:16,2 Corinthians:13,Galatians:6,Ephesians:6,Philippians:4,Colossians:4,1 Thessalonians:5,2 Thessalonians:3,1 Timothy:6,2 Timothy:4,Titus:3,Philemon:1,Hebrews:13,James:5,1 Peter:5,2 Peter:3,1 John:5,2 John:1,3 John:1,Jude:1,Revelation:22"
BOOKS=[(x.rsplit(":",1)[0],int(x.rsplit(":",1)[1])) for p in T.split("|") for x in p.split(",")]
NAMES=[b for b,_ in BOOKS]
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=60).read().decode("utf-8-sig")
def lst(x): return [x[k] for k in sorted(x,key=int)] if isinstance(x,dict) and "verses" not in x else x
def vt(v): return v["text"] if isinstance(v,dict) else v
def chap(c):
    if isinstance(c,dict) and "verses" in c: c=c["verses"]
    return [vt(v).strip() for v in lst(c)]
def norm(j):
    items=j if isinstance(j,list) else lst(j["books"]) if "books" in j else None
    out={}
    for n,b in zip(NAMES,items): out[n]=[chap(c) for c in lst(b["chapters"])]
    return out
def ok(o):
    return len(o)==66 and all(len(o[n])==c for n,c in BOOKS)
def save(o):
    json.dump(o,open("bible-en.json","w",encoding="utf-8"),ensure_ascii=False,separators=(",",":"))
    print("Done. Verses:",sum(len(c) for b in o.values() for c in b),"- bible-en.json created.")
def chapters():
    out={}
    for n,c in BOOKS:
        out[n]=[]
        for i in range(1,c+1):
            sl=n.lower().replace(" ","-")
            try: d=json.loads(get("https://cdn.jsdelivr.net/gh/wldeh/bible-api/bibles/en-kjv/books/%s/chapters/%d.json"%(sl,i)));v=[x["text"].strip() for x in d["data"]]
            except Exception:
                time.sleep(2.2);d=json.loads(get("https://bible-api.com/"+urllib.parse.quote("%s %d"%(n,i))+"?translation=kjv"));v=[x["text"].strip() for x in d["verses"]]
            out[n].append(v);print(n,i,end="\r")
    return out
if len(sys.argv)>1:
    o=norm(json.load(open(sys.argv[1],encoding="utf-8-sig")))
    if not ok(o): sys.exit("That file does not have all 66 books in the expected order.")
    save(o);sys.exit()
for u in ["https://raw.githubusercontent.com/thiagobodruk/bible/master/json/en_kjv.json"]:
    try:
        o=norm(json.loads(get(u)))
        if ok(o): save(o);sys.exit()
    except Exception as e: print("Source failed:",u,e)
print("Downloading chapter by chapter (this can take a while)...")
o=chapters()
if ok(o): save(o)
else: sys.exit("Download incomplete. Run again.")
