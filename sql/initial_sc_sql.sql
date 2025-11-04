-- 图书管理系统表结构
CREATE TABLE Title (
    CallNumber VARCHAR(50) PRIMARY KEY,
    Name VARCHAR(255) NOT NULL,
    ISBN VARCHAR(20),
    Year INTEGER,
    Publisher VARCHAR(255)
);

CREATE TABLE Member (
    MemNo INTEGER PRIMARY KEY,
    AddressCode VARCHAR(20),
    Fname VARCHAR(50),
    MI VARCHAR(10),
    Lname VARCHAR(50),
    Address TEXT,
    Phone VARCHAR(20)
);

CREATE TABLE Book (
    Book_ID INTEGER PRIMARY KEY,
    Edition VARCHAR(10),
    BorrowerMemNo INTEGER,
    BorrowDueDate DATE,
    CallNumber VARCHAR(50),
    FOREIGN KEY (CallNumber) REFERENCES Title(CallNumber),
    FOREIGN KEY (BorrowerMemNo) REFERENCES Member(MemNo)
);

-- 学生选课系统表结构
CREATE TABLE student (
    sno VARCHAR(20) PRIMARY KEY,
    sname VARCHAR(50),
    sgender VARCHAR(10),
    sage INTEGER,
    sdept VARCHAR(50)
);

CREATE TABLE course (
    cno VARCHAR(20) PRIMARY KEY,
    cname VARCHAR(100),
    cpno VARCHAR(20),
    ccredit INTEGER,
    FOREIGN KEY (cpno) REFERENCES course(cno)
);

CREATE TABLE sc (
    sno VARCHAR(20),
    cno VARCHAR(20),
    grade DECIMAL(5,2),
    PRIMARY KEY (sno, cno),
    FOREIGN KEY (sno) REFERENCES student(sno),
    FOREIGN KEY (cno) REFERENCES course(cno)
);