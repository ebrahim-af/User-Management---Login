from tkinter import Frame,Label,Button,Entry,messagebox

from commen_layer.entities.user import User
from business_logic_layer.user_business_logic import UserBusinessLogic

class EditProfil(Frame):
    def __init__(self,window,main_view,userbusinesslogic:UserBusinessLogic):
        super().__init__(window)

        self.main_view = main_view
        self.userbusinesslogic=userbusinesslogic
        self.userid=None
        self.label_name=Label(self,text="firstname")
        self.label_name.grid(row=0, column=0, pady=10, padx=(0, 10), sticky="ew")

        self.entry_name = Entry(self)
        self.entry_name.grid(row=0, column=1, pady=10, padx=(0, 10), sticky="ew")


        self.label_lastname = Label(self, text="lastname")
        self.label_lastname.grid(row=1, column=0, pady=10, padx=(0, 10), sticky="ew")

        self.entry_lastname = Entry(self)
        self.entry_lastname.grid(row=1, column=1, pady=10, padx=(0, 10), sticky="ew")

        self.label_username = Label(self, text='username')
        self.label_username.grid(row=2, column=0, pady=10, padx=(0, 10), sticky="ew")

        self.entry_username = Entry(self)
        self.entry_username.grid(row=2, column=1, pady=10, padx=(0, 10), sticky="ew")

        self.label_password = Label(self,text='password')
        self.label_password.grid(row=3, column=0, pady=10, padx=(0, 10), sticky="ew")

        self.entry_password = Entry(self)
        self.entry_password.grid(row=3, column=1, pady=10, padx=(0, 10), sticky="ew")

        self.button_submit = Button(self,text='submit',command=self.submit)
        self.button_submit.grid(row=4, column=1, pady=10, padx=(0, 10), sticky="ew")

        self.button_back_to_management = Button(self, text='back to management',command=self.backmanagement)
        self.button_back_to_management.grid(row=5, column=1, pady=10, padx=(0, 10), sticky="ew")

    def full_entry(self,user:User):
        self.entry_name.insert(0,user.firstname)
        self.entry_lastname.insert(0,user.lastname)
        self.entry_username.insert(0,user.username)
        self.userid=user.id

    def backmanagement(self):
        self.entry_name.delete(0,'end')
        self.entry_lastname.delete(0,'end')
        self.entry_username.delete(0, 'end')
        self.entry_password.delete(0,'end')
        self.main_view.swich_frame("home")


    def submit(self):
        userid=self.userid
        firstname=self.entry_name.get()
        lastname=self.entry_lastname.get()
        username=self.entry_username.get()
        password=self.entry_password.get()
        response=self.userbusinesslogic.update_profile(firstname,lastname,username,password,userid)
        if response.success=="invalid_password":
            messagebox.showinfo("error password", response.message)
        elif response.success=="invalid_username":
            messagebox.showinfo("error username", response.message)
        elif response.success=="invalid_first_name_or_last_name":
            messagebox.showinfo("error firstname or lastname", response.message)
        elif response.success=="update_shod":
            messagebox.showinfo("user update",response.message)
        elif response.success=="update_shod":
            messagebox.showinfo("Not_update",response.message)

        # برم برای اتصال به یوزر بیزنس لاجیک