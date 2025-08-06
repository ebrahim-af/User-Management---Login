from presention_layer.login import LoginFrame
from presention_layer.home import HomeFrame
from presention_layer.windeo import Window
from presention_layer.user_management import UserManagement
from presention_layer.register import RegisterFrame
from presention_layer.editprofil import EditProfil
from business_logic_layer.user_business_logic import UserBusinessLogic
from commen_layer.decrator import decorator_login

class Mainview():       #kordinitor
    def __init__(self,user_business_logic:UserBusinessLogic):
        self.frames={}
        self.main_window=Window()

        self.add_fream("editprofil", EditProfil(self.main_window, self,user_business_logic))
        self.add_fream("register", RegisterFrame(self.main_window, self,user_business_logic))
        self.add_fream("user_management", UserManagement(self.main_window, self,user_business_logic))
        self.add_fream("home",HomeFrame(self.main_window,self))
        self.add_fream("login",LoginFrame(self.main_window,self,user_business_logic))
        self.main_window.show()

    def add_fream(self,name,frame):
        self.frames[name]=frame
        frame.grid(row=0,column=0,sticky="nsew")


    @decorator_login
    def swich_frame(self,name):
        self.frames[name].tkraise()
        return self.frames[name]