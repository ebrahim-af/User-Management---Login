from tkinter import Frame,Label,Button,Entry,messagebox
from tkinter.ttk import     Treeview
from commen_layer.entities.user import User
from business_logic_layer.user_business_logic import  UserBusinessLogic
from commen_layer.decrator import decorator_login

class UserManagement(Frame):
    def __init__(self,window,main_view,user_business_logic):
        super().__init__(window)

        self.main_view = main_view
        self.user_business_logic=user_business_logic

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)

        self.search_label = Label(self, text="Search")
        self.search_label.grid(row=0, column=0, pady=10, padx=10, sticky="e")

        self.search_entry = Entry(self)
        self.search_entry.grid(row=0, column=1, pady=10, padx=(0, 10), sticky="ew")

        self.search_button = Button(self, text="Search",command=self.serachuser)
        self.search_button.grid(row=0, column=2, pady=10, padx=(0, 10), sticky="w")

        self.active_button = Button(self, text="Active",command=self.activeuser)
        self.active_button.grid(row=1, column=1, pady=(0, 10), padx=0, sticky="w")

        self.deactive_button = Button(self, text="Deactive",command=self.deactive_user)
        self.deactive_button.grid(row=1, column=2, pady=(0, 10), padx=0, sticky="e")

        # self.refresh = Button(self, text="refresh",command=self.set_curent_user)
        # self.refresh.grid(row=1, column=1, pady=(0, 10), padx=0, sticky="e")

        self.user_treeview = Treeview(self, columns=("firstname", "lastname", "username", "status", "role"))
        self.user_treeview.grid(row=2, column=1, columnspan=6,pady=(0, 10), padx=(0, 10), sticky="nsew")

        self.user_treeview.heading('#0', text='NO')
        self.user_treeview.heading('#1', text='First Name')
        self.user_treeview.heading('#2', text='Last Name')
        self.user_treeview.heading('#3', text='user name')
        self.user_treeview.heading('#4', text='status')
        self.user_treeview.heading('#5', text='role id')

        self.user_treeview.column('#0', width=70)
        self.user_treeview.column('#1', width=100)
        self.user_treeview.column('#2', width=100)
        self.user_treeview.column('#3', width=100)
        self.user_treeview.column('#4', width=70)
        self.user_treeview.column('#5', width=80)

        self.back_button = Button(self, text="Back to Home",command=self.backtohome)
        self.back_button.grid(row=3, column=1, pady=(0, 10), padx=(0, 10), sticky="w")
    def backtohome(self):
          self.main_view.swich_frame("home")


    def set_curent_user(self,curentuser:User):
        # user_business_logic=UserBusinessLogic()   #hh
        user_list=self.user_business_logic.get_user(curentuser)
        # print(user_list.data)
        user_list_data=user_list.data
        if user_list_data:
            self.load_user_treeview(user_list_data)



    @decorator_login
    def load_user_treeview(self,user_list_data):

            if self.user_treeview.get_children():
                self.user_treeview.delete(*self.user_treeview.get_children())

            row_number = 1
            for row in user_list_data:
                # print(row.id, row.firstname)

                self.user_treeview.insert('',
                                          'end',
                                          iid=row.id,
                                          text=row_number,
                                          values=(row.firstname, row.lastname, row.username, row.status, row.role_id)
                                          )
                row_number += 1

    def serachuser(self):
        search_parameter=self.search_entry.get()
        # user_business_logic=UserBusinessLogic()  #hh
        userlist=self.user_business_logic.searchuser_logic(search_parameter)
        if userlist:
            self.load_user_treeview(userlist)
        elif userlist==None:
            messagebox.showerror("Not found","کاربر یا کاربرانی با این نام وجود ندارند")


    @decorator_login
    def activeuser(self):
        if  self.user_treeview.selection():
            select_id = int(self.user_treeview.selection()[0])
            # print(select_id)
            # user_business_logic=UserBusinessLogic()  #hh
            result=self.user_business_logic.business_activeuser(select_id)

            if result==True:
                messagebox.showinfo("active user","active user ok")
            else:
                messagebox.showinfo("no active user", "آپدیت انحام نشد")
        else:
            messagebox.showinfo("not select", "please select user")


    @decorator_login
    def deactive_user(self):

        if  self.user_treeview.selection():
            select_id = int(self.user_treeview.selection()[0])
            # print(select_id)
            # user_business_logic=UserBusinessLogic()  #hh
            result=self.user_business_logic.business_deactiveuser(select_id)
            if result==True:
                messagebox.showinfo("deactive user","deactive user ok")
            else:
                messagebox.showinfo("no active user", "آپدیت انحام نشد")
        else:
            messagebox.showinfo("not select", "please select user")



