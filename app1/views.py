from django.shortcuts import render,redirect
from django.http import HttpResponse
import psycopg2 as ps2

def connect_db():
    try:
        conn = ps2.connect(database='test_db',user='hods',password='123',host='localhost',port='5432')
        print('connect db success!')
    except Exception as e:
        print('connect db error:',e)
    else:
        return conn
    return None

def close_db_connection(conn):
    conn.commit()
    conn.close()

# Create your views here.

def login(request):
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
        return render(request, 'registration.html',{'error':'reg error'})
    finally:
        if 'conn' in locals():
            close_db_connection(conn)
        
    return render(request,'login.html')

def index(req):
    if req.method=="POST":
        print(req.POST)
        print(req.POST.get('email'))
        print(req.POST.get('password'))
    name='db_design'
    list=['a','b','c',1,2,3]
    dict={"name":"alex",'age':12,"grade":12}
    list_dict_view=[
        {"name":"alex",'age':12,"grade":12},
        {"name":"sone",'age':13,"grade":13},
        {"name":"soro",'age':14,"grade":14}
    ]
    return render(req,'index.html',{
        'name':name,
        'list':list,
        'dict':dict,
        'list_dict':list_dict_view
    })

def registration(req):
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
        redirect('/login/')
    except Exception as e:
        conn.rollback()
        print(f"db error:{str(e)}")
        return render(req, 'registration.html',{'error':'reg error'})
    finally:
        if 'conn' in locals():
            close_db_connection(conn)

    return render(req,'registration.html')

