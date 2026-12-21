-- 宾馆客房管理系统数据库初始化（总文件）
-- 由六位组员各自的 SQL 片段按功能顺序拼装而成：
-- 基础数据 -> 客房预定 -> 前台管理 -> 房间处理 -> 房价与查询 -> 统计与投诉
-- 执行前先建库：CREATE DATABASE hotel_room_management DEFAULT CHARACTER SET utf8mb4;
-- 然后：mysql -u root -p hotel_room_management < db/initializeTables.sql

-- ===== 赵欣怡（basic-data）=====
-- 赵欣怡（basic-data）：基础数据维护：用户和权限、客房信息、客房消费商品信息
-- 本文件是该模块负责的建表 SQL 片段，整体初始化文件 db/initializeTables.sql 按功能顺序拼装六份片段。
-- 建表语句待 E-R 图转关系模式定版后填入。

-- ===== 程浩然（reservation）=====
-- 程浩然（reservation）：客房预定：预订、取消、超时未入住自动取消、预订查询
-- 本文件是该模块负责的建表 SQL 片段，整体初始化文件 db/initializeTables.sql 按功能顺序拼装六份片段。
-- 建表语句待 E-R 图转关系模式定版后填入。

-- ===== 邹文豪（front-desk）=====
-- 邹文豪（front-desk）：前台管理：入住分房、预收房款或押金、客房消费、换房 / 续住、退房结算
-- 本文件是该模块负责的建表 SQL 片段，整体初始化文件 db/initializeTables.sql 按功能顺序拼装六份片段。
-- 建表语句待 E-R 图转关系模式定版后填入。

-- ===== 刘泽阳（housekeeping）=====
-- 刘泽阳（housekeeping）：房间处理：入住期间清洁、退房检查、清洁任务通知与完成状态
-- 本文件是该模块负责的建表 SQL 片段，整体初始化文件 db/initializeTables.sql 按功能顺序拼装六份片段。
-- 建表语句待 E-R 图转关系模式定版后填入。

-- ===== 王学鑫（pricing-query）=====
-- 王学鑫（pricing-query）：房间价格规则、入住历史查询、在店客人查询、入住率统计
-- 本文件是该模块负责的建表 SQL 片段，整体初始化文件 db/initializeTables.sql 按功能顺序拼装六份片段。
-- 建表语句待 E-R 图转关系模式定版后填入。

-- ===== 詹天润（statistics-complaint）=====
-- 詹天润（statistics-complaint）：房间状态与可入住空房查询、月 / 年营业额统计、顾客投诉处理
-- 本文件是该模块负责的建表 SQL 片段，整体初始化文件 db/initializeTables.sql 按功能顺序拼装六份片段。
-- 建表语句待 E-R 图转关系模式定版后填入。

