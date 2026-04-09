from flask import Flask,request,redirect,url_for,render_template,make_response
from datetime import datetime
app=Flask(__name__)
users={}
statements={}
@app.route('/')
def home():
    return render_template('welcome-page.html')
@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        print(request.form)
        username=request.form.get('username')
        useremail=request.form.get('useremail')
        userpassword=request.form.get('userpassword')
        userpinno=request.form.get('userpinno')
        userphone=request.form.get('userphone')
        if username not in users:
            users[username]={'email':useremail,'password':userpassword,'pinno':userpinno,
            'amount':0}
            if username not in statements:
                statements[username]={'deposit_statements':[],'withdraw_statements':[]}
                print(statements[username])
            return redirect(url_for('login'))
            # return users
        else:
            return f'username already existed'
    return render_template('register.html')

@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        login_username=request.form['username']
        login_password=request.form['userpassword'] #111
        if login_username in users:
            if login_password==users[login_username]['password']:
                resp=make_response(redirect(url_for("dashboard")))#create response object to set cookie
                resp.set_cookie('user',login_username)#creating cookie key-value pair using resp object
                return resp
            else:
                return 'invalid password'
        else:
            return 'invalid username'
    return render_template('login.html')
@app.route('/dashboard')
def dashboard():
    if request.cookies.get('user'):
        return render_template('dashboard.html')
    else:
        return redirect(url_for('login'))
@app.route('/deposit',methods=['GET','POST'])
def deposit():
    if request.cookies.get('user'):
        if request.method=='POST':
            deposit_amount=int(request.form['deposit_amount'])
            username=request.cookies.get('user')#anusha
            if deposit_amount>0:
                if deposit_amount%100==0:
                    if deposit_amount<=50000:
                        users[username]['amount']=users[username]['amount']+deposit_amount
                        
                        deposit_time=datetime.now()
                        deposit_data=(deposit_amount,deposit_time)
                        statements[username]['deposit_statements'].append(deposit_data)
                        # print(statements[username]['deposit_statements'])
                        return redirect(url_for("balance"))


                    else:
                     return f'amount exceed than 50000'
                else:
                 return f'amount should be multiple of 100'
            else:
                return 'amount shoulb be > 0'
        return render_template('deposit.html')
    else:
        return redirect(url_for('login'))
@app.route('/withdraw',methods=['GET','POST'])
def withdraw():
    if request.cookies.get('user'):
        if request.method=='POST':
            withdraw_amount=int(request.form['withdraw_amount'])
            username=request.cookies.get('user') #anusha
            balance_amount=users[username]['amount']
            if withdraw_amount>0:
                if withdraw_amount%100==0:
                    if withdraw_amount<=balance_amount:
                        users[username]['amount']=  users[username]['amount']-withdraw_amount
                        withdraw_time=datetime.now()
                        withdraw_data=(withdraw_amount,withdraw_time)
                        statements[username]['withdraw_statements'].append(withdraw_data)
                        # print(statements[username])
                        return redirect(url_for('balance'))
                    else:
                        return f'Amount insufficiant'
                else:
                    return f'Amount should be multiple of 100'
            else:
                return 'Amount should be > 0'
        return render_template('withdraw.html')
    else:
        return redirect(url_for('login'))
@app.route('/balance')
def balance():
    if request.cookies.get('user'):
        username=request.cookies.get('user')
        balance_amount=users[username]['amount']
        return render_template('balance.html',balance_amount=balance_amount)
    else:
        return redirect(url_for('login'))
@app.route('/userstatement')
def userstatement():
    if request.cookies.get('user'):
        username=request.cookies.get('user')
        deposit_userstatements=statements[username]['deposit_statements']
        withdraw_userstatements=statements[username]['withdraw_statements']
        return render_template('statements.html',deposit_userstatements=deposit_userstatements,withdraw_userstatements=withdraw_userstatements)
    else:
        return redirect(url_for('login'))
@app.route('/userlogout')
def userlogout():
    if request.cookies.get('user'):
        username=request.cookies.get('user')
        resp=make_response(redirect(url_for('login')))
        resp.delete_cookie('user')
        return resp
    else:
        return redirect(url_for('login')) 

# @app.route('/dummy')
# def dummy():
#     print(users)
#     return render_template('dummy.html',users=users) 
if __name__=='__main__':
    app.run(use_reloader=True,debug=True)

 









    
