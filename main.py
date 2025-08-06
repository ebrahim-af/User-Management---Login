from presention_layer.mainview import Mainview
from business_logic_layer.user_business_logic import UserBusinessLogic
from dada_access_layer.user_data_accesslayer import UserDataAccess


Mainview(UserBusinessLogic(UserDataAccess()))   #kordinitor
# business=UserBusinessLogic(UserDataAccess())   #kordinitor  این دو خط پایین معادل تک خط بالاست_ روش دیگه اینستنس گرفتن
# mainvi=Mainview(business)
