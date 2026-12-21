import json, urllib.request, urllib.error
BASE="http://localhost:8080/api"
def call(m,p,b=None):
    req=urllib.request.Request(BASE+p,method=m,data=json.dumps(b).encode() if b is not None else None,headers={"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(req) as r: return json.loads(r.read())
    except urllib.error.HTTPError as e: return json.loads(e.read())
res=[]
def check(n,c,d=""): res.append(c); print(("PASS" if c else "FAIL"),n,d)

# 报价会员价 vs 普通价
q1=call("GET","/pricing-query/quote?roomTypeId=1&date=2026-12-25")
q2=call("GET","/pricing-query/quote?roomTypeId=1&date=2026-12-25&memberLevel=GOLD")
check("报价普通",q1["code"]==0,str(q1["data"]))
check("报价会员",q2["code"]==0,str(q2["data"]))

# 入住历史/在店客人
h=call("GET","/pricing-query/stay-history?customerId=1")
check("入住历史",h["code"]==0,f"{len(h['data'])}条")
g=call("GET","/pricing-query/current-guests")
check("在店客人",g["code"]==0,f"{len(g['data'])}人")

# 房务分派不存在的人
tasks=call("GET","/housekeeping/tasks")["data"]
pend=[t for t in tasks if t["status"] in ("PENDING","ASSIGNED")]
if pend:
    r=call("POST",f"/housekeeping/tasks/{pend[0]['taskId']}/assign",{"assigneeId":9999})
    check("房务分派不存在员工被拒",r["code"]!=0,r["message"])

# 预定转入住
r=call("POST","/reservation/reservations",{"customerId":2,"roomTypeId":1,"roomCount":1,
  "plannedCheckIn":"2026-12-21T14:00:00","plannedCheckOut":"2026-12-22T12:00:00"})
if r["code"]==0:
    rid=r["data"]["reservationId"]
    rooms=call("GET","/statistics-complaint/available-rooms?start=2026-12-21T14:00:00&end=2026-12-22T12:00:00")["data"]
    std=[x for x in rooms if x.get("roomTypeName")=="标准间"]
    if std:
        ci=call("POST","/front-desk/check-ins",{"customerId":2,"reservationId":rid,
            "roomIds":[std[0]["roomId"]],"expectedCheckOut":"2026-12-22T12:00:00"})
        check("预定转入住",ci["code"]==0,ci["message"])
        lst=call("GET","/reservation/reservations")["data"]
        st=[x["status"] for x in lst if x["reservationId"]==rid]
        check("预定状态变已入住",st==["CHECKED_IN"],str(st))
        if ci["code"]==0:
            call("POST",f"/front-desk/check-ins/{ci['data']['checkInId']}/checkout",{"payMethod":"CASH"})

# 营业额非法年月
r=call("GET","/statistics-complaint/revenue/monthly?year=2026&month=13")
check("营业额月份13被拒",r["code"]!=0,r["message"])
r=call("GET","/statistics-complaint/revenue/yearly?year=abc")
check("营业额年份非数字被拒",r["code"]!=0,r["message"])

# 基础数据关键字查询/编辑用户留空密码
r=call("GET","/basic-data/rooms?keyword=301")
check("客房关键字查询",r["code"]==0 and len(r["data"])>=1,f"{len(r['data'])}条")
users=call("GET","/basic-data/users")["data"]
if users:
    u=users[0]
    r=call("PUT",f"/basic-data/users/{u['userId']}",{"username":u["username"],"password":"",
        "realName":u["realName"],"phone":u.get("phone")})
    check("编辑用户密码留空",r["code"]==0,r["message"])

# 投诉按状态筛选
r=call("GET","/statistics-complaint/complaints?status=DONE")
check("投诉状态筛选",r["code"]==0,f"{len(r['data'])}条")

print(f"\n=== {sum(res)}/{len(res)} PASS ===")
