from tkinter import Frame,Label,Button,Entry,messagebox
from business_logic_layer.user_business_logic import UserBusinessLogic
from commen_layer.decrator import decorator_login

class RegisterFrame(Frame):
    def __init__(self,window,main_view,userbusinesslogic:UserBusinessLogic):
        super().__init__(window)

        self.main_view = main_view
        self.userbusinesslogic=userbusinesslogic
        self.label_name=Label(self,text="name")
        self.label_name.grid(row=0,column=0,pady=10,padx=10,sticky='e')

        self.entry_name=Entry(self)
        self.entry_name.grid(row=0, column=1, pady=10, padx=(0,10), sticky='e')

        self.label_lastname = Label(self, text="lastname")
        self.label_lastname.grid(row=1, column=0, pady=10, padx=(0,10), sticky='e')

        self.entry_lastname = Entry(self)
        self.entry_lastname.grid(row=1, column=1, pady=10, padx=(0, 10), sticky='e')

        self.label_username = Label(self, text="username")
        self.label_username.grid(row=2, column=0, pady=10, padx=(0, 10), sticky='e')

        self.entry_username = Entry(self)
        self.entry_username.grid(row=2, column=1, pady=10, padx=(0, 10), sticky='e')

        self.label_password = Label(self, text="password")
        self.label_password.grid(row=3, column=0, pady=10, padx=(0, 10), sticky='e')

        self.entry_password = Entry(self)
        self.entry_password.grid(row=3, column=1, pady=10, padx=(0, 10), sticky='e')

        self.submit_button=Button(self,text="submit",command=self.submit)
        self.submit_button.grid(row=4, column=1, pady=10, padx=(0, 10), sticky='e')

        self.gotologin = Button(self, text="go to login", command=self.gotologin)
        self.gotologin.grid(row=5, column=1, pady=10, padx=(0, 10), sticky='e')


    @decorator_login
    def submit(self):
            firstname = self.entry_name.get()
            lastname = self.entry_lastname.get()
            username = self.entry_username.get()
            password = self.entry_password.get()
            # userbusinesslogic=UserBusinessLogic()  #hh
            response=self.userbusinesslogic.register(firstname,lastname,username,password)
            if response.success=="regiter_shod" :
                self.entry_name.delete(0, 'end')
                self.entry_lastname.delete(0, 'end')
                self.entry_username.delete(0, 'end')
                self.entry_password.delete(0, 'end')
                messagebox.showerror("register shod",response.message)
            elif response.success=="invalid_password":
                messagebox.showerror("register faild", response.message)
            elif response.success=="invalid_username":
                messagebox.showerror("register faild", response.message)
            elif response.success == "invalid_first_name_or_last_name":
                messagebox.showerror("register faild", response.message)
            elif response.success=="register_nashod":
                messagebox.showerror("register faild",response.message)

    def gotologin(self):
        # swich to login
         self.main_view.swich_frame("login")
         self.entry_name.delete(0,'end')
         self.entry_lastname.delete(0,'end')
         self.entry_username.delete(0,'end')
         self.entry_password.delete(0,'end')
