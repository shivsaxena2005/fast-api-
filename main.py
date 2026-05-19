from import_libraries import *
load_dotenv()
app = FastAPI()

conn = psycopg2.connect(
    host = "localhost",
    database="students",
    user="postgres",
    password="shiv@0101",
    port="5432"
)

conn1 = psycopg2.connect(
    host = 'localhost',
    database = 'credentials',
    user = 'postgres',
    password = 'shiv@0101',
    port = "5432"
)


templates = Jinja2Templates(directory="templates")


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request= request, 
        name = "home.html",
        context={}
        )

@app.api_route("/login",methods = ['POST','GET'])
async def login(request: Request,token : str = Cookie(None)):
    if(request.method == 'POST'):
        try:
            form = await request.form()
            email = form["email"]
            password = form["password"]
            curr1 = conn1.cursor()
            curr1.execute("SELECT * FROM credential")
            data = curr1.fetchall()
            print((email,password) ,data)
            if((email,password) in data):
                payload = {
                    "email": email,
                    "password": password,
                    "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=30)
                }
                token = jwt.encode(payload, os.getenv("SECRET_KEY"), algorithm=os.getenv("ALGORITHM"))

                
                response = templates.TemplateResponse(
                    request= request, 
                    name = "main.html",
                    context={"result": "Login Successful"}
                )
                response.set_cookie(key="token", value=token, httponly=True)
                return(response)
            else:
                return templates.TemplateResponse(
                    request= request, 
                    name = "home.html",
                    context={"result": "Invalid email or password"}
                )
        except Exception as e:        

            return templates.TemplateResponse(
                request= request, 
                name = "home.html",
                context={"result": f"An error occurred while processing your request,{e}"}
        )
    else:
        return(templates.TemplateResponse(
            request = request,
            name = 'main.html',
            context = {}
        ))
@app.api_route("/register",methods = ['POST','GET'])
async def register(request: Request,email:str=None,password:str=None):
    if(request.method == 'POST'):    
        try:
            form = await request.form()
            email = form["email"]
            password = form["password"]
            curr1 = conn1.cursor()
            curr1.execute("SELECT * FROM credential")
            data = curr1.fetchall()
            if((email,password) in data):
                return templates.TemplateResponse(
                    request= request, 
                    name = "register.html",
                    context={"result": "User already exists"}
                )
            else:
                curr1.execute("INSERT INTO credential (email, password) VALUES (%s, %s)", (email, password))
                conn1.commit()
                return templates.TemplateResponse(
                    request= request, 
                    name = "home.html",
                    context={"result": "Registration successful"}
                )
        except Exception as e:        

            return templates.TemplateResponse(
                request= request, 
                name = "register.html",
                context={"result": "An error occurred while processing your request"}
        )
    else:
        return(templates.TemplateResponse(
            request = request,
            name = 'register.html',
            context = {}
        ))      


@app.api_route("/logout",methods = ['POST','GET'])
def logout(request: Request,token: str = Cookie(None)):
    if(token == None):
        return(templates.TemplateResponse(
            request = request,
            name = 'home.html',
            context = {}
        ))
    if(request.method == 'POST'):
        if(token == None):
            return({'message':'hello'})
        try:
            print("1")
            decoded = jwt.decode(token,os.getenv('SECRET_KEY'),algorithms=[os.getenv('ALGORITHM')])
            print("2")
            response = templates.TemplateResponse(
                request= request, 
                name = "home.html",
                context={"result": "LOG OUT"}
            )
            response.delete_cookie(key ='token')
            return(response)
        except Exception as e:        

            return templates.TemplateResponse(
                request= request, 
                name = "home.html",
                context={"result": f"An error occurred while processing your request {e}"}
        )
    else:
        return(templates.TemplateResponse(
            request = request,
            name = 'main.html',
            context = {}
        ))

@app.api_route('/add',methods = ['POST','GET'])
async def add_data(request:Request,token : str = Cookie(None)):
    if(token == None):
        return(templates.TemplateResponse(
            request = request,
            name = 'home.html',
            context = {}
        ))
    # print("3")
    if(request.method == 'POST'):    
        try:
            if(token == None):
                # print("1")
                return(
                    templates.TemplateResponse(
                        request = request,
                        name = 'home.html',
                        context = {"result":"Un-Authorize ACCESS"}
                    )
                )
            else:
                # print("4")
                to = jwt.decode(token,os.getenv('SECRET_KEY'),algorithms=[os.getenv('ALGORITHM')]) 
                # print("55")   
                curr1 = conn1.cursor()
                curr1.execute('select * from credential')
                data = curr1.fetchall()
                if((to['email'],to['password']) in data):
                    print("1")
                    form = await request.form()
                    id = form['id']
                    name = form['name']
                    age = form['age']
                    curr2 = conn.cursor()
                    curr2.execute('select * from Student')
                    data = curr2.fetchall()
                    for i in range(len(data)):
                        # print(type(data[i][0]) , type(id))
                        if(str(data[i][0]) == id):
                            print("hello")
                            return(templates.TemplateResponse(
                                request = request,
                                name = 'add_student.html',
                                context = {'result':'Already Student Exist'}
                            ))
                    else:
                        curr2.execute('insert into student(id,name,age) values(%s,%s,%s)',(id,name,age))
                        conn.commit()
                        return(
                            templates.TemplateResponse(
                                request = request,
                                name = 'main.html',
                                context = {'result':'Data Added'}
                            )
                        )
        except Exception as e:
            return({'message' : f'Error {e}'})               
    else:
        return(templates.TemplateResponse(
            request = request,
            name = 'add_student.html',
            context = {'result' : ''}
        ))    


@app.api_route('/view_data',methods = ['POST','GET'])
async def view_data(request:Request,token : str = Cookie(None)):
    if(token == None):
        return(templates.TemplateResponse(
            request = request,
            name = 'home.html',
            context = {}
        ))
    if(request.method == 'GET'):      
        if(token == None):
            return(
                templates.TemplateResponse(
                    request = request,
                    name = 'home.html',
                    context = {'result':'An-Authorization Access'}
                )
            )
        try:
            print("1")
            deco = jwt.decode(token,os.getenv('SECRET_KEY'),algorithms=[os.getenv('ALGORITHM')])
            print("2")
            curr1 = conn1.cursor()
            curr1.execute('select * from credential')
            data = curr1.fetchall()
            print("3")
            if((deco['email'],deco['password']) in data):
                curr = conn.cursor()
                curr.execute('select * from student')
                print("4")
                data = curr.fetchall()
                print(data)
                return(
                    templates.TemplateResponse(
                        request = request,
                        name = 'view_data.html',
                        context = {'result':data}
                    )
                )
            else:    
                templates.TemplateResponse(
                    request = request,
                    name = 'home.html',
                    context = {'result':'An-Authorization Access'}
                )
        except Exception as e:
            return({'message' : f'Error {e}'})     
    else:
        return(templates.TemplateResponse(
            request = request,
            name = 'main.html',
            context = {'result':'hello bhai'}
        ))





@app.api_route('/update',methods = ['POST','GET'])
async def update_data(request:Request,token : str = Cookie(None)):
    if(token == None):
        return(templates.TemplateResponse(
            request = request,
            name = 'home.html',
            context = {}
        ))
    print("1")
    if(request.method == 'POST'):
        print("3")
        if(token == None):
            return(
                templates.TemplateResponse(
                    request = request,
                    name = 'home.html',
                    context = {'result':'An-Authorize Access'}
                )
            )
        try:
            form = await request.form()
            id = form['id']
            new_name = form['name']
            new_age = form['age']
            print("4")
            de = jwt.decode(token,os.getenv('SECRET_KEY'),algorithms=[os.getenv('ALGORITHM')])
            curr1 = conn1.cursor()
            curr1.execute('select * from credential')
            data = curr1.fetchall()
            print("5")
            print((de['email'],de['password']) in data)
            if((de['email'],(de['password'])) in data):  #Need Checking
                curr = conn.cursor()
                curr.execute('UPDATE student set name = %s,age = %s where id = %s',(new_name,new_age,id))
                conn.commit()
                if(curr.rowcount == 0):
                    return(templates.TemplateResponse(
                        request = request,
                        name = 'update_data.html',
                        context = {'result':'Id Not Match'}
                    ))
                else:
                    return(templates.TemplateResponse(
                        request = request,
                        name = 'main.html',
                        context = {'result':'Data Updated'}
                    ))
            else:
                return({'message':"Yes you can't find-out error"})    

        except Exception as e:
            return({'message':f'Error, {e}'})
    else:
        print("2")
        return(templates.TemplateResponse(
            request=request,
            name = 'update_data.html',
            context = {}
        )) 
    

@app.api_route('/delete',methods = ['POST','GET'])  
async def delete(request : Request,token : str = Cookie(None)):
    if(token == None):
        return(templates.TemplateResponse(
            request = request,
            name = 'home.html',
            context = {}
        ))
    print("1")
    if(request.method == 'POST'):
        if(token == None):
            return(templates.TemplateResponse(
                request = request,
                name = 'home.html',
                context = 'Un-Authorize Access'
            ))  
        else:
            try:        
                decoded = jwt.decode(token,os.getenv('SECRET_KEY'),algorithms=[os.getenv('ALGORITHM')])
                form = await request.form()
                id = form['id']
                curr = conn.cursor()
                curr.execute('select * from student')
                data = curr.fetchall()
                print(data,id)
                for i in range(len(data)):
                    if(str(data[i][0]) == str(id)):
                        curr = conn.cursor()
                        id = str(id)
                        curr.execute('delete from student where id = %s',(data[i][0],))
                        return(templates.TemplateResponse(
                            request = request,
                            name = 'main.html',
                            context = {'result':'Data Delete'}
                        ))
                else:
                    return(templates.TemplateResponse(
                        request = request,
                        name = 'main.html',
                        context = {'result':'Id is not present'}
                    ))    
            
            except Exception as e:
                return({'message':f'Error is: {e}'})
    else:
        print("2")
        return(templates.TemplateResponse(
            request = request,
            name = 'delete.html',
            context = {}
        ))
            