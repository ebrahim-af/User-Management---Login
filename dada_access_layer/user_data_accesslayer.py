import sqlite3
from . import database_name
from commen_layer.entities.user import User


class UserDataAccess:
    def get_user(self,username,password):
        with sqlite3.connect(database_name) as connection:
            cursor=connection.cursor()
            cursor.execute("""
                               SELECT id,
                                   firstname,
                                   lastname,
                                   username,
                                   password,
                                   status,role_id
                                   FROM login
                                   where username=?
                                   and password = ?
                                   """,[username,password])
            data=cursor.fetchone()  #(1,paras,sakhi,...)
            if data:
                # user=User(*data)   #  به روش قدیم  class_method  بدونه
                user=User.create_with_tuple(data)  #   با روش   class_method
                return user
            else:
                return None

    def get_user_without_curentuser(self,user_id:int):
        user_list=[]
        with sqlite3.connect(database_name) as connection:
            cursor = connection.cursor()
            cursor.execute("""
                                     SELECT id,
                                         firstname,
                                         lastname,
                                         username,
                                         password,
                                         status,role_id
                                         FROM login
                                         where id !=?""",[user_id])
            data=cursor.fetchall()
            for row in data:
                # user=User(*row)  ##  به روش قدیم  class_method  بدونه
                user=User.create_with_tuple(row)  # با روش   class_method
                user_list.append(user)
        return user_list

    def registertodatabase(self,firstname,lastname,username,password):
        with sqlite3.connect(database_name) as connection:
            cursor=connection.cursor()
            cursor.execute("""INSERT INTO login (
                          
                          firstname,
                          lastname,
                          username,
                          password
                          
                      )
                      VALUES (
                          ?,
                          ?,
                          ?,
                          ?
                      )""",[firstname,lastname,username,password])
            connection.commit()
            return True

    def serachuser_mangement(self,search_parameter):

            user_list = []
            with sqlite3.connect(database_name) as connection:
                cursor = connection.cursor()
                cursor.execute("""
                                         SELECT id,
                                             firstname,
                                             lastname,  
                                             username,'%{search_key}%'
                                             password,
                                             status,role_id
                                             FROM login
                                             where lastname like ? and role_id !=2""", [f'%{search_parameter}%'])
                data = cursor.fetchall()     #search_parameter
                for row in data:
                    # user = User(*row)  ##  به روش قدیم  class_method  بدونه
                    user=User.create_with_tuple(row)  #  با روش   class_method                    user_list.append(user)
                    user_list.append(user)
            if len(user_list)>0:
                return user_list
            else:
                return None

    def activeuser_dataaccses(self,select_id):
        with sqlite3.connect(database_name) as connection:
            cursor = connection.cursor()
            cursor.execute("""UPDATE login
                                   SET 
                                       status = 2
                                 WHERE id = ? """,[select_id])
            if cursor.rowcount >0:
                return True
            else:
                return False



    def deactiveuser_dataaccses(self,select_id):
        with sqlite3.connect(database_name) as connection:
            cursor = connection.cursor()
            cursor.execute("""UPDATE login
                                   SET 
                                       status = 1
                                 WHERE id = ? """,[select_id])

            if cursor.rowcount > 0:
                return True
            else:
                return False

    def update_profile_dataaccess(self,firstname,lastname,username,password,id):
        with sqlite3.connect(database_name) as connection:
            cursor = connection.cursor()
            cursor.execute("""UPDATE login
                                   SET 
                                       firstname=?,
                                       lastname=?,  
                                       username=?,
                                       password=?
                                 WHERE id = ? """,[firstname,lastname,username,password,id])
            if cursor.rowcount > 0:
                return True
            else:
                return False
