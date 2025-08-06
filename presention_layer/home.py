from tkinter import Frame,Label,Button
from commen_layer.entities.user import User
from presention_layer.editprofil import EditProfil


class HomeFrame(Frame):
    def __init__(self,window,main_view):
        super().__init__(window)
        self.user=None
        self.main_view=main_view

        self.grid_columnconfigure(0,weight=1)

        self.welcome_label=Label(self)
        self.welcome_label.grid(row=0,column=0,pady=10,padx=10)

        self.button_user_management=Button(self,text="user managment",command=self.go_to_user_management)

        self.button_editprofil = Button(self, text="edit profil", command=self.editprofil)
        self.button_editprofil.grid(row=3, column=0, pady=(0, 10), padx=10, sticky='ew')


        self.button_logout = Button(self, text="logout",command=self.logout)
        self.button_logout.grid(row=4, column=0, pady=(0,10), padx=10, sticky='ew')

    def set_current_user(self,user=User):
        self.welcome_label.config(text=f"welcome {user.firstname} {user.lastname} {user.role_id}")
        self.user=user
        match self.user.role_id:
            case "admin":
                 self.button_user_management.grid(row=2, column=0, pady=(0, 10), padx=10, sticky='ew')
            case "default user":
                 self.button_user_management.grid_forget()
    def logout(self):
        self.main_view.swich_frame("login")

    def go_to_user_management(self):
        user_management_frame=self.main_view.swich_frame("user_management")
        user_management_frame.set_curent_user(self.user)

    def editprofil(self):
         home_1=self.main_view.swich_frame("editprofil")
         home_1.full_entry(self.user)

         # print(self.user.lastname)
         #
         # print(self.user.lastname,self.user.username)





