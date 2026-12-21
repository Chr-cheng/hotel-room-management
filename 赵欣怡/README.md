# 赵欣怡

负责模块：`basic-data` —— 基础数据维护：用户和权限、客房信息、客房消费商品信息

本目录放本人负责的全部文件（摆件副本，便于按人查看与提交）：

- `java/`：后端 Java 文件
- `xml/`：MyBatis Mapper XML 文件
- `sql/basic-data.sql`：本模块负责的建表 SQL 片段
- `frontend/`：前端页面、接口封装与路由

整体可运行工程由六人文件拼装而成：后端在 `backend/src/main/java/com/hotel/basicdata/`（src 里按模块分包），
前端在 `frontend/src/modules/basic-data/`，数据库总初始化文件为 `db/initializeTables.sql`。
改代码时以整体工程为准，改完同步一份到本目录。
