import json, urllib.request, urllib.error
BASE="http://localhost:8080/api"
def call(m,p,b=None):
    req=urllib.request.Request(BASE+p,method=m,data=json.dumps(b).encode() if b is not None else None,headers={"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(req) as r: return json.loads(r.read())
    except urllib.error.HTTPError as e: return json.loads(e.read())
res=[]
def check(n,c,d=""): res.append(c); print(("PASS" if c else "FAIL"),n,d)

# 投诉处理人不存在
c=call("POST","/statistics-complaint/complaints",{"customerId":1,"content":"深测投诉"})
if c["code"]==0:
    cid=c["data"]["complaintId"]
    r=call("POST",f"/statistics-complaint/complaints/{cid}/handle",{"handlerId":9999,"status":"PROCESSING"})
    check("投诉处理人不存在被拒",r["code"]!=0,r["message"])
    r=call("POST","/statistics-complaint/complaints/99999/handle",{"handlerId":1,"status":"PROCESSING"})
    check("投诉不存在被拒",r["code"]!=0,r["message"])

# 入住同住人不存在 / 房间不存在
r=call("POST","/front-desk/check-ins",{"customerId":1,"roomIds":[9999],"expectedCheckOut":"2026-12-24T12:00:00"})
check("入住不存在房间被拒",r["code"]!=0,r["message"])
rooms=call("GET","/statistics-complaint/room-statuses")["data"]
avail=[x for x in rooms if x["available"]]
if avail:
    rid=avail[0]["roomId"]
    r=call("POST","/front-desk/check-ins",{"customerId":1,"roomIds":[rid],"guestCustomerIds":[9999],
        "expectedCheckOut":"2026-12-24T12:00:00"})
    check("入住同住人不存在被拒",r["code"]!=0,r["message"])

# 房价规则删除不存在 / 删除后报价回落
r=call("DELETE","/pricing-query/price-rules/99999")
check("删除不存在规则被拒",r["code"]!=0,r["message"])

# 预定超时检查接口
r=call("POST","/reservation/expire-overdue")
check("预定超时检查",r["code"]==0,r["message"])

# 房务给不存在房间建任务
r=call("POST","/housekeeping/tasks",{"roomId":9999,"taskType":"CLEAN"})
check("房务不存在房间被拒",r["code"]!=0,r["message"])

# 基础数据编辑不存在
r=call("PUT","/basic-data/rooms/99999",{"roomNo":"999","floor":9,"roomTypeId":1})
check("编辑不存在客房被拒",r["code"]!=0,r["message"])
r=call("PATCH","/basic-data/rooms/99999/status",{"status":"DISABLED"})
check("停用不存在客房被拒",r["code"]!=0,r["message"])

# 消费后库存扣减核对
goods=call("GET","/basic-data/goods")["data"]
g=[x for x in goods if x["stockQty"]>2]
checkins=call("GET","/front-desk/check-ins")["data"]
active=[x for x in checkins if x["status"]=="CHECKED_IN"]
if g and active:
    before=g[0]["stockQty"]
    r=call("POST",f"/front-desk/check-ins/{active[0]['checkInId']}/consumptions",
           {"goodsId":g[0]["goodsId"],"quantity":2})
    after=[x["stockQty"] for x in call("GET","/basic-data/goods")["data"] if x["goodsId"]==g[0]["goodsId"]][0]
    check("消费扣库存",r["code"]==0 and after==before-2,f"{before}->{after}")

print(f"\n=== {sum(res)}/{len(res)} PASS ===")
