from unittest import TestCase, removeResult
from unittest.mock import MagicMock
from commen_layer.response import response
from commen_layer.entities.user import User
from business_logic_layer.user_business_logic import UserBusinessLogic
from dada_access_layer.user_data_accesslayer import UserDataAccess

class MainTest (TestCase):
    def test_login(self):

        mock_data_access=MagicMock(spec=UserDataAccess)
        mock_data_access.get_user.return_value=User(id=None,firstname="parsa",lastname="sakhi",username="parsa1",password="123456", status=2, role_id=1 )

        userbusinesslogic=UserBusinessLogic(mock_data_access)

        result=userbusinesslogic.login("parsa1","123456")

        self.assertIsInstance(result,response)
        self.assertEqual(result.success,True)
        result = userbusinesslogic.login("1", "")
        self.assertEqual(result.success, False)
        result = userbusinesslogic.login("", "1")
        self.assertEqual(result.success, False)
        result = userbusinesslogic.login("", "")
        self.assertEqual(result.success, False)

    def test_get_user(self):
        mock_data_access = MagicMock(spec=UserDataAccess)
        mock_data_access.get_user.return_value = User(id=None, firstname="parsa", lastname="sakhi", username="parsa1",password="123456", status=2, role_id=1)

        userbusinesslogic=UserBusinessLogic(mock_data_access)
        user=User(id=None, firstname="parsa", lastname="sakhi", username="parsa1",password="123456", status=2, role_id=1)
        result=userbusinesslogic.get_user(user)
        self.assertIsInstance(result, response)

    def test_register(self):
        mock_data_access = MagicMock(spec=UserDataAccess)

        userbusinesslogic = UserBusinessLogic(mock_data_access)

        result = userbusinesslogic.register(firstname="parsa", lastname="sakhi", username="parsa1",password="123456")
        self.assertIsInstance(result,response)

    def test_searchuser_logic(self):
        mock_data_access = MagicMock(spec=UserDataAccess)
        mock_data_access.serachuser_mangement.return_value = [User(id=None, firstname="parsa", lastname="sakhi", username="parsa1",
                                                      password="123456", status=2, role_id=1),User(id=None, firstname="ebrahim", lastname="sakhi", username="ebrahim1",
                                                      password="123456", status=2, role_id=1)]

        userbusinesslogic = UserBusinessLogic(mock_data_access)
        result=userbusinesslogic.searchuser_logic("sakhi")
        self.assertIsInstance(result,list)
        mock_data_access.serachuser_mangement.return_value=None
        result = userbusinesslogic.searchuser_logic("sakhi")
        self.assertEqual(result,None)

    def test_business_activeuser(self):     # میتونستیم اینرا در دو تابع جدا  بنویسیم
        mock_data_access = MagicMock(spec=UserDataAccess)
        mock_data_access.activeuser_dataaccses.return_value =True
        userbusinesslogic = UserBusinessLogic(mock_data_access)
        result=userbusinesslogic.business_activeuser(12)
        self.assertEqual(result,True)
        mock_data_access.activeuser_dataaccses.return_value = False
        result = userbusinesslogic.business_activeuser(12)
        self.assertEqual(result, False)

    def test_business_deactiveuser(self):
        mock_data_access = MagicMock(spec=UserDataAccess)
        mock_data_access.deactiveuser_dataaccses.return_value = True
        userbusinesslogic = UserBusinessLogic(mock_data_access)
        result = userbusinesslogic.business_deactiveuser(12)
        self.assertEqual(result, True)
        mock_data_access.deactiveuser_dataaccses.return_value = False
        result = userbusinesslogic.business_deactiveuser(12)
        self.assertEqual(result, False)

    def test_update_profile_1_True(self):
        mock_data_access = MagicMock(spec=UserDataAccess)
        mock_data_access.update_profile_dataaccess.return_value = True
        userbusinesslogic = UserBusinessLogic(mock_data_access)
        result = userbusinesslogic.update_profile(firstname="parsa", lastname="sakhi", username="parsa1",password="123456",id=12)
        self.assertIsInstance(result,response)

    def test_update_profile_2_Flase(self):
        mock_data_access = MagicMock(spec=UserDataAccess)
        mock_data_access.update_profile_dataaccess.return_value = False
        userbusinesslogic = UserBusinessLogic(mock_data_access)
        result = userbusinesslogic.update_profile(firstname="parsa", lastname="sakhi", username="parsa1",password="123456",id=12)
        self.assertIsInstance(result,response)






