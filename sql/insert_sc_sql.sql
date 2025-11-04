-- 插入图书管理系统数据
INSERT INTO Title VALUES ('Call123', 'Iliad', 'ISBN123', 1997, 'Homer Publishing'); 
INSERT INTO Title VALUES ('Call124', 'Odyssey', 'ISBN124', 1997, 'Homer Publishing'); 
INSERT INTO Title VALUES ('Call125', 'Database Systems', 'ISBN125', 1999, 'AWL'); 
INSERT INTO Title VALUES ('Call126', '100% Financial Accounting', 'ISBN126', 1997, 'McGrawHill');

INSERT INTO Member VALUES (123, 'PA 123', 'John', '', 'Summers', '4615 Forbes Ave, Pittsburgh, PA 15213', '412-268-0001'); 
INSERT INTO Member VALUES (124, 'GA 124', 'Jon', '', 'Butterworth', '10 Fifth Ave, Atlanta, GA 30332', '404-894-0001');
INSERT INTO Member VALUES (125, 'PA 125', 'Susan', 'B', 'Carlione', '4600 Verona Road, Pittsburgh, PA 15217', '412-200-0001'); 
INSERT INTO Member VALUES (126, 'NC 126', 'Mohammed', '', 'Ismail', '250 Peachtree Street, Salem, NC 15213', '421-268-0001'); 
INSERT INTO Member VALUES (127, 'PA 127', 'Asterio', '', 'Tanaka', '415 Craig Street, Pittsburgh, PA 15213', '412-220-0001'); 

INSERT INTO Book VALUES (123, '1', 123, '2012-01-12', 'Call123'); 
INSERT INTO Book VALUES (223, '1', 125, '2012-09-11', 'Call123'); 
INSERT INTO Book VALUES (124, '1', 124, '2012-06-09', 'Call124'); 
INSERT INTO Book VALUES (224, '1', 125, '2012-11-11', 'Call124'); 
INSERT INTO Book VALUES (125, '1', 125, '2012-11-11', 'Call125');
INSERT INTO Book VALUES (225, '1', NULL, NULL, 'Call125'); 
INSERT INTO Book VALUES (126, '1', 125, '2012-11-11', 'Call126'); 
INSERT INTO Book VALUES (226, '1', NULL, NULL, 'Call126');

-- 插入学生选课系统数据
INSERT INTO student (sno, sname, sgender, sage, sdept) VALUES ('2019001', '张三', '男', 20, 'CS');
INSERT INTO student (sno, sname, sgender, sage, sdept) VALUES ('2019002', '李四', '女', 19, 'SE');

INSERT INTO course (cno, cname, cpno, ccredit) VALUES ('C001', '数据库系统', NULL, 4);
INSERT INTO course (cno, cname, cpno, ccredit) VALUES ('C002', '高等数学', NULL, 5);
INSERT INTO course (cno, cname, cpno, ccredit) VALUES ('C003', '软件工程', 'C001', 3);
INSERT INTO course (cno, cname, cpno, ccredit) VALUES ('C004', 'C语言程序设计', NULL, 3);

-- 张三（2019001）选课
INSERT INTO sc (sno, cno, grade) VALUES ('2019001', 'C001', 88.5); -- 数据库系统
INSERT INTO sc (sno, cno, grade) VALUES ('2019001', 'C002', 76.0); -- 高等数学
INSERT INTO sc (sno, cno, grade) VALUES ('2019001', 'C004', 92.0); -- C语言程序设计

-- 李四（2019002）选课
INSERT INTO sc (sno, cno, grade) VALUES ('2019002', 'C002', 85.5); -- 高等数学
INSERT INTO sc (sno, cno, grade) VALUES ('2019002', 'C003', 79.0); -- 软件工程
INSERT INTO sc (sno, cno, grade) VALUES ('2019002', 'C004', 81.5); -- C语言程序设计