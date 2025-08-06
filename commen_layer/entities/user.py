from commen_layer.entities.user_status import UserStatus

class descriptor_firstname_lastname_cheker:
    def __init__(self,min,max):
        self.minlenght=min
        self.maxlenght=max
    def __set_name__(self, owner, name):
        self._attribute_name=name
    def __get__(self, instance, owner):
        return instance.__dict__[self._attribute_name]
    def __set__(self, instance, value):
        if not isinstance(value,str) or len(value)<self.minlenght or len(value)>self.maxlenght:
            if self.minlenght==2:
                raise ValueError("Invalid Value-fistname")
            if self.minlenght==3:
                raise ValueError("Invalid Value-lastname")
        instance.__dict__[self._attribute_name]=value



class User :
    firstname=descriptor_firstname_lastname_cheker(2,50)
    lastname=descriptor_firstname_lastname_cheker(3,75)
    def __init__(self,id,firstname,lastname,username,password,status,role_id):
        self.id=id
        self.firstname=firstname
        self.lastname=lastname
        self.username=username
        self.password=password
        self.status=status
        self.role_id=None
        
        match role_id:
            case 1:
                self.role_id="default user"
            case 2:
                self.role_id="admin"
            case _:
                raise ValueError("invalid role_id")


    @property
    def username(self):
        return self._username

    @username.setter
    def username(self,new_value):
        if not isinstance(new_value, str) or len(new_value) < 3 or len(new_value) > 20:
            raise ValueError("Invalid Value-username")
        self._username=new_value

    @property
    def password(self):
        return self._password

    @password.setter
    def password(self, new_value1):
        if not isinstance(new_value1, str) or len(new_value1) < 6 :
            raise ValueError("Invalid Value-password")
        self._password = new_value1

    @classmethod
    def create_with_tuple(cls,tuple_data):
            return cls(*tuple_data)
