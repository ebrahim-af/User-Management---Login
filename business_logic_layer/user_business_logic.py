
from commen_layer.response import response
from dada_access_layer.user_data_accesslayer import UserDataAccess
from commen_layer.entities.user import User
from commen_layer.entities.user_status import UserStatus
import hashlib

class UserBusinessLogic:
    def __init__(self,userdataaccess:UserDataAccess):
        # self.userdataaccess = UserDataAccess()    # hh
        self.userdataaccess=userdataaccess
    def login(self,username,password):
        #validation
        if len(username)<3 or len(password)<6:
            return response(False,"bad request")



        password = hashlib.md5(password.encode())
        password = password.hexdigest()
        user=self.userdataaccess.get_user(username, password)


        if user:
            userstatus_1 = UserStatus(user.status)    #  استفاده ازenum
            if userstatus_1==userstatus_1.active:       #    استفاده از   enum
                return  response(True,None,user)
            else:
                return response(False,"call to support")
        else:
            return response(False,"invalid password or username")

    def get_user(self,curentuser:User):
        if curentuser.role_id=="admin":
            user_list=self.userdataaccess.get_user_without_curentuser(curentuser.id)
            return response(True,None,user_list)
        else:
            return response(False,"invalid access")

    def register(self,firstname,lastname,username,password):
        # validate
        # if len(firstname)<3 or len(lastname)<3 or len(username)<3 or len(password)<6 :
        #     return response(False,"bad data")
        try:
            tupel1=(None,firstname,lastname,username,password,None,None)
            user1=User.create_with_tuple(tupel1)
        except ValueError as e:
            error_message=str(e)
            if "Invalid Value-password" in error_message:
                return response("invalid_password", "پسورد اشتباه است پسورد صحیح وارد گنید")
            if "Invalid Value-username" in error_message:
                return response("invalid_username", "یوزر نام اشتباه است  صحیح وارد گنید")
            if "Invalid Value-fistname" in error_message:
                return response("invalid_first_name_or_last_name", "نام را صحیح وارد کنید")
            if "Invalid Value-lastname" in error_message:
                return response("invalid_first_name_or_last_name", "نام خانوادگی را صحیح وارد کنید")

        password = hashlib.md5(password.encode())
        password = password.hexdigest()
        user=self.userdataaccess.registertodatabase(firstname,lastname,username,password)
        if user:
             return response("regiter_shod","register okeyyy")
        else:
            return response("register_nashod","faild register")



    def searchuser_logic(self,search_parameter):
        user_data_accsess_layer=self.userdataaccess
        userlist=user_data_accsess_layer.serachuser_mangement(search_parameter)
        if userlist:
             return userlist
        elif userlist==None:
            return None

    def business_activeuser(self,select_id):
        user_data_accses=self.userdataaccess
        result=user_data_accses.activeuser_dataaccses(select_id)
        if result==True:
            return True
        else:
            return False


    def business_deactiveuser(self,select_id):
        user_data_accses=self.userdataaccess
        result=user_data_accses.deactiveuser_dataaccses(select_id)
        if result == True:
            return True
        else:
            return False

    def update_profile(self,firstname,lastname,username,password,id):
        try:
            tupel1=(None,firstname,lastname,username,password,None,None)
            user2=User.create_with_tuple(tupel1)
        except ValueError as e:
            error_message=str(e)
            if "Invalid Value-password" in error_message:
                return response("invalid_password", "پسورد اشتباه است پسورد صحیح وارد گنید")
            if "Invalid Value-username" in error_message:
                return response("invalid_username", "یوزر نام اشتباه است  صحیح وارد گنید")
            if "Invalid Value-fistname" in error_message:
                return response("invalid_first_name_or_last_name", "نام را صحیح وارد کنید")
            if "Invalid Value-lastname" in error_message:
                return response("invalid_first_name_or_last_name", "نام خانوادگی را صحیح وارد کنید")
        password = hashlib.md5(password.encode())
        password = password.hexdigest()
        result=self.userdataaccess.update_profile_dataaccess(firstname,lastname,username,password,id)
        if result==True:
            return response("update_shod","آپدیت انجام شد")
        elif result==False:
            return response("Not_update", "آپدیت انجام نشد")




