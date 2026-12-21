import json, urllib.request

BASE = "http://localhost:8080/api"
def call(method, path, body=None):
    req = urllib.request.Request(BASE + path, method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        return json.loads(e.read())

results = []
def check(name, cond, detail=""):
    results.append(cond)
    print(("PASS" if cond else "FAIL"), name, detail)

# 预定参数组合
r = call("POST", "/reservation/reservations", {"customerId":1,"roomTypeId":1,"roomCount":1,
    "plannedCheckIn":"2026-12-29T14:00:00","plannedCheckOut":"2026-12-28T12:00:00"})
check("预定离店早于到店被拒", r["code"] != 0, r["message"])
r = call("POST", "/reservation/reservations", {"customerId":1,"roomTypeId":1,"roomCount":0,
    "plannedCheckIn":"2026-12-28T14:00:00","plannedCheckOut":"2026-12-29T12:00:00"})
check("预定间数0被拒", r["code"] != 0, r["message"])
r = call("POST", "/reservation/reservations", {"customerId":9999,"roomTypeId":1,"roomCount":1,
    "plannedCheckIn":"2026-12-28T14:00:00","plannedCheckOut":"2026-12-29T12:00:00"})
check("预定不存在顾客被拒", r["code"] != 0, r["message"])
r = call("POST", "/reservation/reservations", {"customerId":1,"roomTypeId":1,"roomCount":99,
    "plannedCheckIn":"2026-12-28T14:00:00","plannedCheckOut":"2026-12-29T12:00:00"})
check("预定超量被拒", r["code"] != 0, r["message"])

# 基础数据组合
r = call("POST", "/basic-data/users", {"username":"admin","password":"123456","realName":"重复"})
check("重复账号被拒409", r["code"] == 409, r["message"])
r = call("POST", "/basic-data/room-types", {"typeName":"负价房","basePrice":-10,"capacity":2})
check("房型负价格被拒", r["code"] != 0, r["message"])
r = call("POST", "/basic-data/rooms", {"roomNo":"301","floor":3,"roomTypeId":1})
check("重复房号被拒", r["code"] != 0, r["message"])

# 前台组合：先入住501? 用可用房查询找一间
rooms = call("GET", "/statistics-complaint/room-statuses")["data"]
avail = [x for x in rooms if x["available"]]
check("有可用房", len(avail) > 0, str([x["roomNo"] for x in avail]))
room_id = avail[0]["roomId"]
r = call("POST", "/front-desk/check-ins", {"customerId":2,"roomIds":[room_id],
    "expectedCheckOut":"2026-12-24T12:00:00"})
check("入住成功", r["code"] == 0, r["message"])
cid = r["data"]["checkInId"] if r["code"] == 0 else None
r2 = call("POST", "/front-desk/check-ins", {"customerId":3,"roomIds":[room_id],
    "expectedCheckOut":"2026-12-24T12:00:00"})
check("重复入住同一间被拒", r2["code"] != 0, r2["message"])
dirty = [x for x in rooms if not x["available"] and not x["occupied"]]
if dirty:
    r3 = call("POST", "/front-desk/check-ins", {"customerId":3,"roomIds":[dirty[0]["roomId"]],
        "expectedCheckOut":"2026-12-24T12:00:00"})
    check("入住脏房被拒", r3["code"] != 0, r3["message"])
if cid:
    r = call("POST", f"/front-desk/check-ins/{cid}/payments",
             {"paymentType":"DEPOSIT","amount":-100,"payMethod":"WECHAT"})
    check("负金额收款被拒", r["code"] != 0, r["message"])
    r = call("POST", f"/front-desk/check-ins/{cid}/payments",
             {"paymentType":"DEPOSIT","amount":0,"payMethod":"WECHAT"})
    check("零金额收款被拒", r["code"] != 0, r["message"])
    r = call("POST", f"/front-desk/check-ins/{cid}/consumptions", {"goodsId":1,"quantity":0})
    check("消费数量0被拒", r["code"] != 0, r["message"])
    r = call("POST", f"/front-desk/check-ins/{cid}/consumptions", {"goodsId":1,"quantity":99999})
    check("消费超库存被拒", r["code"] != 0, r["message"])
    r = call("POST", f"/front-desk/check-ins/{cid}/checkout", {"payMethod":"WECHAT"})
    check("退房成功", r["code"] == 0, r["message"])
    r = call("POST", f"/front-desk/check-ins/{cid}/checkout", {"payMethod":"WECHAT"})
    check("重复退房被拒", r["code"] != 0, r["message"])
    r = call("POST", f"/front-desk/check-ins/{cid}/consumptions", {"goodsId":1,"quantity":1})
    check("退房后消费被拒", r["code"] != 0, r["message"])

# 投诉组合
r = call("POST", "/statistics-complaint/complaints", {"customerId":1,"content":"组合测试投诉"})
comp_id = r["data"]["complaintId"] if r["code"] == 0 else None
check("投诉登记", r["code"] == 0, r["message"])
if comp_id:
    r = call("POST", f"/statistics-complaint/complaints/{comp_id}/handle",
             {"handlerId":1,"status":"DONE","result":""})
    check("投诉完成无结果被拒", r["code"] != 0, r["message"])
    r = call("POST", f"/statistics-complaint/complaints/{comp_id}/handle",
             {"handlerId":1,"status":"DONE","result":"已处理"})
    check("投诉完成有结果成功", r["code"] == 0, r["message"])
    r = call("POST", f"/statistics-complaint/complaints/{comp_id}/handle",
             {"handlerId":1,"status":"PROCESSING"})
    check("已完成投诉再受理被拒", r["code"] != 0, r["message"])

# 房务组合
r = call("POST", "/housekeeping/tasks", {"roomId":1,"taskType":"DAILY_CLEAN"})
r2 = call("POST", "/housekeeping/tasks", {"roomId":1,"taskType":"DAILY_CLEAN"})
check("房务重复每日任务被拒", r2["code"] != 0, r2["message"])

# 营业额口径一致性
m = call("GET", "/statistics-complaint/revenue/monthly?year=2026&month=12")["data"]
y = call("GET", "/statistics-complaint/revenue/yearly?year=2026")["data"]
check("月营业额<=年营业额", float(m["revenue"]) <= float(y["revenue"]),
      f"月{m['revenue']} 年{y['revenue']}")

print(f"\n=== {sum(results)}/{len(results)} PASS ===")
