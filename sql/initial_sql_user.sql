-- 1.初始化数据库中的 test_user 表

-- 删除旧表（可选，避免重复）
DROP TABLE IF EXISTS test_user;

-- 创建用户表
CREATE TABLE test_user (
    user_email VARCHAR(30) NOT NULL UNIQUE,
    user_name VARCHAR(30) NOT NULL,        
    user_password VARCHAR(100) NOT NULL
);


