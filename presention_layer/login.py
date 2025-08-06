import random
from tkinter import Frame, Label, Button, Entry, messagebox, BooleanVar, Image
from tkinter.ttk    import Checkbutton
from business_logic_layer.user_business_logic import UserBusinessLogic
from tkinter import PhotoImage
from captcha.image import ImageCaptcha
from commen_layer.decrator import decorator_login



class LoginFrame(Frame):
    def __init__(self,window,main_view,userbusinesslogic:UserBusinessLogic):  # formi ra ke mikhaie frame rosh namaysh dadeh beshe ro br onvan vorodi midim behesh
        super().__init__(window)     # formi ra ke mikhaie frame rosh namaysh dadeh beshe ro br onvan vorodi midim behesh

        self.main_view=main_view
        self.userbusinesslogic=userbusinesslogic
        self.temp_random_str=None
        self.grid_columnconfigure(1, weight=1)

        self.user_name_lable=Label(self,text="user name")
        self.user_name_lable.grid(row=0,column=0,pady=10,padx=(10),sticky="e")

        self.entry_name=Entry(self)
        self.entry_name.grid(row=0,column=1,pady=10,padx=(0,10),sticky="ew")

        self.password_lable = Label(self, text="password")
        self.password_lable.grid(row=1, column=0, pady=(0,10), padx=(10), sticky="e")



        self.entry_password = Entry(self,show="*")
        self.entry_password.grid(row=1, column=1, pady=(0,10), padx=(0, 10), sticky="ew")

        self.remember_varibale=BooleanVar(value=False)
        self.check_remember=Checkbutton(self,text="remember me?",variable=self.remember_varibale)
        self.check_remember.grid(row=2, column=1, pady=(0,10), padx=(0, 10), sticky="w")

        self.entry_captcha= Entry(self)
        self.entry_captcha.grid(row=3, column=1, pady=(0, 10), padx=(0, 10), sticky="ew")

        #icon=PhotoImage(file="aaasss.png").subsample(60,60)
        self.icon=PhotoImage(file="C:/Users/ebi/PycharmProjects/login_1404-2-11/presention_layer/image1.png").subsample(70,70)

        self.button_eye=Button(self,text = "eye",image=self.icon,command=self.eyes)
        self.button_eye.grid(row=2, column=1, pady=(0, 10), padx=(0, 10), sticky="e")



        self.login_button=Button(self,text="login",command=self.login)
        self.login_button.grid(row=4,column=1, pady=(0,10), padx=(0,10), sticky="w")

        self.refresh_captcha_button = Button(self, text="refresh", command=self.captcha_random)
        self.refresh_captcha_button.grid(row=4, column=1, pady=(0, 10), padx=(0, 10), sticky="e")


        self.captcha_random()


        self.register_button = Button(self, text="register",command=self.register)
        self.register_button.grid(row=5,column = 1, pady = (0, 10), padx = (0, 10), sticky = "w")

        self.read_file()  #برای remember me



    @decorator_login
    def login(self):
        self.entry_password.config(show="*")  #زمانی که کاربر دکمه چشم را میزند اگر روی حالت غیر ستاره باشد و وارد لاگین بشیم برای اینکه روی حالت غیر ستاره نباشد در این خط روی حالت ستاره میذاریم
        username=self.entry_name.get()
        password=self.entry_password.get()
        # userbusinesslogic=UserBusinessLogic() #hh
        response=self.userbusinesslogic.login(username,password)
        text1=self.entry_captcha.get()
        if response.success and (text1==self.temp_random_str):
            # swich to frame home
            home_frame=self.main_view.swich_frame("home")
            home_frame.set_current_user(response.data)
            # self.entry_name.delete(0,'end')
            self.entry_password.delete(0,'end')
            if self.remember_varibale.get():
                file_1=open("save_username.txt",mode='w')
                print(username,file=file_1)
                file_1.close()

        else:
            if text1 != self.temp_random_str:
                messagebox.showerror("captcha invalid","captcha false")
            if not(response.success):
                messagebox.showerror("login failed",response.message)

    def read_file(self):
        with open("save_username.txt", 'r', encoding='utf8') as file_2:
            first_line = file_2.readline()
            self.entry_name.insert(0,first_line.strip())



    def eyes(self):

              # self.entry_password.config(show="")
              if self.entry_password['show']=='*' :
                  self.entry_password.config(show="")
              else :

                  self.entry_password.config(show="*")

    def register(self):
         self.main_view.swich_frame("register")


    def captcha_random(self):
        temp_rand = random.randint(123456, 999999)
        self.temp_random_str = str(temp_rand)
        image = ImageCaptcha(width=200, height=100)
        image.write(self.temp_random_str, 'captcha.png')
        self.icon2 = PhotoImage(file="captcha.png").subsample(2, 2)
        self.capcha_lable = Label(self, image=self.icon2)
        self.capcha_lable.grid(row=3, column=1, pady=(0, 10), padx=(10), sticky="e")

