from django.shortcuts import render,redirect
from django.http import HttpResponse
import psycopg2 as ps2

def connect_db():
    #连接数据库，在此处修改数据库参数
    try:
        conn = ps2.connect(database='s_sc',user='postgres',password='123456',host='localhost',port='5432')
        print('connect db success!')
    except Exception as e:
        print('connect db error:',e)
    else:
        return conn
    return None

def close_db_connection(conn):
    #关闭数据库连接
    if conn is not None:
        try:
            conn.commit()
        except Exception as e:
            print(f"Commit error: {e}")
        finally:
            conn.close()


def login(request):
    #登录页视图
    print(request.GET)
    print(request.POST)
    username=request.POST.get('username')
    password=request.POST.get('password')
    # 核对信息
    try:
        conn=connect_db()
        cur=conn.cursor()
        cur.execute("select user_password from test_user where user_name=%s;",(username,))
        result=cur.fetchone()
        if result:
            real_psw=result[0]
            if real_psw==password:
                print("核对信息正确")
                return redirect('/index/')
            else:
                print("密码错误")
        else:
            print("用户名或密码错误")
    except Exception as e:
        conn.rollback()
        print(f"db error:{str(e)}")
        return render(request, 'login.html',{'error':'reg error'})
    finally:
        if 'conn' in locals():
            close_db_connection(conn)
        
    return render(request,'login.html')

def index(req):
    #主页视图 - 添加图书管理数据显示
    books_data = []
    book_stats = {
        'total_books': 0,
        'borrowed_books': 0,
        'available_books': 0
    }
    
    try:
        conn = connect_db()
        if conn:
            cur = conn.cursor()
            
            # 获取图书列表数据（包括书名、借阅信息等）
            cur.execute("""
                SELECT 
                    b.Book_ID,
                    t.Name as Title,
                    t.ISBN,
                    t.Publisher,
                    t.Year,
                    b.Edition,
                    b.BorrowDueDate,
                    CASE 
                        WHEN b.BorrowerMemNo IS NOT NULL THEN '已借出'
                        ELSE '可借阅'
                    END as Status,
                    CASE 
                        WHEN b.BorrowerMemNo IS NOT NULL THEN 
                            CONCAT(m.Fname, ' ', COALESCE(m.MI, ''), ' ', m.Lname)
                        ELSE ''
                    END as BorrowerName
                FROM Book b
                INNER JOIN Title t ON b.CallNumber = t.CallNumber
                LEFT JOIN Member m ON b.BorrowerMemNo = m.MemNo
                ORDER BY b.Book_ID
                LIMIT 20
            """)
            
            books = cur.fetchall()
            
            # 转换为字典列表，方便模板使用
            for book in books:
                book_dict = {
                    'id': book[0],
                    'title': book[1],
                    'isbn': book[2],
                    'publisher': book[3],
                    'year': book[4],
                    'edition': book[5],
                    'due_date': book[6],
                    'status': book[7],
                    'borrower': book[8]
                }
                books_data.append(book_dict)
            
            # 获取图书统计信息
            cur.execute("SELECT COUNT(*) FROM Book")
            book_stats['total_books'] = cur.fetchone()[0]
            
            cur.execute("SELECT COUNT(*) FROM Book WHERE BorrowerMemNo IS NOT NULL")
            book_stats['borrowed_books'] = cur.fetchone()[0]
            
            book_stats['available_books'] = book_stats['total_books'] - book_stats['borrowed_books']
            
    except Exception as e:
        print(f"数据库查询错误: {e}")
    finally:
        if 'conn' in locals():
            close_db_connection(conn)
    
    # 原有的测试数据
    name='db_design'
    list=['a','b','c',1,2,3]
    dict={"name":"alex",'age':12,"grade":12}
    list_dict_view=[
        {"name":"alex",'age':12,"grade":12},
        {"name":"sone",'age':13,"grade":13},
        {"name":"soro",'age':14,"grade":14}
    ]
    
    return render(req,'index.html',{
        'name': name,
        'list': list,
        'dict': dict,
        'list_dict': list_dict_view,
        'books': books_data,  # 添加图书数据
        'book_stats': book_stats  # 添加图书统计信息
    })
def index(req):
    #主页视图 - 添加图书管理数据显示
    books_data = []
    book_stats = {
        'total_books': 0,
        'borrowed_books': 0,
        'available_books': 0
    }
    
    try:
        conn = connect_db()
        if conn:
            cur = conn.cursor()
            
            # 获取图书列表数据（包括书名、借阅信息等）
            cur.execute("""
                SELECT 
                    b.Book_ID,
                    t.Name as Title,
                    t.ISBN,
                    t.Publisher,
                    t.Year,
                    b.Edition,
                    b.BorrowDueDate,
                    CASE 
                        WHEN b.BorrowerMemNo IS NOT NULL THEN '已借出'
                        ELSE '可借阅'
                    END as Status,
                    CASE 
                        WHEN b.BorrowerMemNo IS NOT NULL THEN 
                            CONCAT(m.Fname, ' ', COALESCE(m.MI, ''), ' ', m.Lname)
                        ELSE ''
                    END as BorrowerName
                FROM Book b
                INNER JOIN Title t ON b.CallNumber = t.CallNumber
                LEFT JOIN Member m ON b.BorrowerMemNo = m.MemNo
                ORDER BY b.Book_ID
                LIMIT 20
            """)
            
            books = cur.fetchall()
            
            # 转换为字典列表，确保数据类型正确
            for book in books:
                book_dict = {
                    'id': int(book[0]),  # Book_ID 是整数
                    'title': str(book[1]) if book[1] else '',  # Title 是字符串
                    'isbn': str(book[2]) if book[2] else '',  # ISBN 是字符串
                    'publisher': str(book[3]) if book[3] else '',  # Publisher 是字符串
                    'year': int(book[4]) if book[4] else 0,  # Year 是整数
                    'edition': str(book[5]) if book[5] else '',  # Edition 是字符串
                    'due_date': str(book[6]) if book[6] else '',  # BorrowDueDate 是日期字符串
                    'status': str(book[7]) if book[7] else '',  # Status 是字符串
                    'borrower': str(book[8]) if book[8] else ''  # BorrowerName 是字符串
                }
                books_data.append(book_dict)
            
            # 获取图书统计信息
            cur.execute("SELECT COUNT(*) FROM Book")
            book_stats['total_books'] = int(cur.fetchone()[0])
            
            cur.execute("SELECT COUNT(*) FROM Book WHERE BorrowerMemNo IS NOT NULL")
            book_stats['borrowed_books'] = int(cur.fetchone()[0])
            
            book_stats['available_books'] = book_stats['total_books'] - book_stats['borrowed_books']
            
    except Exception as e:
        print(f"数据库查询错误: {e}")
    finally:
        if 'conn' in locals():
            close_db_connection(conn)
    
    
    return render(req, 'index.html', {
        'books': books_data,  # 图书数据
        'book_stats': book_stats  # 图书统计信息
    })

def registration(req):
    #注册页视图
    print(req.method)
    email=req.POST.get('email')
    username=req.POST.get('username')
    password=req.POST.get('password')
    # 连接数据库
    try:
        conn=connect_db()
        cur=conn.cursor()
        cur.execute("SELECT user_email FROM test_user WHERE user_email = %s;",(email,)) 
            
        if cur.fetchone():
            print('邮箱重复')  
            return render(req,'registration.html',{
                'email_exists':True,
                'email':email
            })          
        cur.execute("create table if not exists test_user(user_email varchar(30) NOT NULL UNIQUE, user_name varchar(30), user_password varchar(100));")
        cur.execute("insert into test_user (user_email,user_name,user_password) values (%s, %s, %s);",(email,username,password))
        conn.commit()
        # 重定向
        return redirect('/login/')  
    except Exception as e:
        conn.rollback()
        print(f"db error:{str(e)}")
        return render(req, 'registration.html',{'error':'reg error'})
    finally:
        if 'conn' in locals():
            close_db_connection(conn)

    return render(req,'registration.html')

