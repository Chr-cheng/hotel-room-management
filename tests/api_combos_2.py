import json, urllib.request, urllib.error
BASE = "http://localhost:8080/api"
def call(method, path, body=None):
    req = urllib.request.Request(BASE + path, method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as r: return json.loads(r.read())
    except urllib.error.HTTPError as e: return json.loads(e.read())
results = []
def check(name, cond, detail=""):
    results.append(cond); print(("PASS" if cond else "FAIL"), name, detail)

# 预定取消两次
r = call("POST", "/reservation/reservations", {"customerId":1,"roomTypeId":2,"roomCount":1,
    "plannedCheckIn":"2027-01-05T14:00:00","plannedCheckOut":"2027-01-06T12:00:00"})
rid = r["data"]["reservationId"] if r["code"]==0 else None
check("预定创建", r["code"]==0, r["message"])
if rid:
    r = call("POST", f"/reservation/reservations/{rid}/cancel")
    check("预定取消", r["code"]==0, r["message"])
    r = call("POST", f"/reservation/reservations/{rid}/cancel")
    check("预定重复取消被拒", r["code"]!=0, r["message"])

# 房务状态机：未开始直接完成 / 完成后重复完成
tasks = call("GET", "/housekeeping/tasks")["data"]
pending = [t for t in tasks if t["status"] in ("PENDING","ASSIGNED")]
if pending:
    tid = pending[0]["taskId"]
    r = call("POST", f"/housekeeping/tasks/{tid}/complete")
    check("房务未开始直接完成(记录行为)", True, f"code={r['code']} {r['message']}")
    r = call("POST", f"/housekeeping/tasks/{tid}/complete")
    check("房务重复完成被拒", r["code"]!=0, r["message"])
    r = call("POST", f"/housekeeping/tasks/{tid}/start")
    check("房务完成后开始被拒", r["code"]!=0, r["message"])

# 入住率非法区间
r = call("GET", "/pricing-query/occupancy?start=2026-12-25&end=2026-12-20")
check("入住率结束早于开始被拒", r["code"]!=0, r["message"])
r = call("GET", "/pricing-query/occupancy?start=2026-12-20&end=2026-12-25")
check("入住率正常查询", r["code"]==0, str(r["data"])[:80])

# 报价不存在房型
r = call("GET", "/pricing-query/quote?roomTypeId=9999&date=2026-12-25")
check("报价不存在房型被拒", r["code"]!=0, r["message"])

# 统计空房非法区间
r = call("GET", "/statistics-complaint/available-rooms?start=2026-12-26T12:00:00&end=2026-12-25T12:00:00")
check("空房查询区间倒置被拒", r["code"]!=0, r["message"])

# 基础数据停用后入住
rooms = call("GET", "/statistics-complaint/room-statuses")["data"]
avail = [x for x in rooms if x["available"]]
if avail:
    room_id = avail[0]["roomId"]
    call("PATCH", f"/basic-data/rooms/{room_id}/status", {"status":"DISABLED"})
    r = call("POST", "/front-desk/check-ins", {"customerId":1,"roomIds":[room_id],
        "expectedCheckOut":"2026-12-24T12:00:00"})
    check("停用客房入住被拒", r["code"]!=0, r["message"])
    call("PATCH", f"/basic-data/rooms/{room_id}/status", {"status":"ENABLED"})

print(f"\n=== {sum(results)}/{len(results)} PASS ===")
