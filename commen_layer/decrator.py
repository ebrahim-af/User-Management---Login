import sqlite3
import functools
import datetime
import time

def decorator_login(main_function):
    @functools.wraps(main_function)
    def wrapper(*args, **kwargs):
        time_call =datetime.datetime.now().strftime("%Y-%m,%d %H:%M:%S")
        time1 =time.time()
        result = main_function(*args, **kwargs)
        time2 = time.time()
        time3 =time2 -time1
        # time3 =str(time3)

        with sqlite3.connect("login.db") as connection:
            cursor = connection.cursor()
            cursor.execute("""INSERT INTO performans_loger (

                                 call_datedtime,
                                 execution_tome,
                                 function_name

                             )
                             VALUES (
                                 ?,
                                 ?,
                                 ?

                             )""", [time_call, time3, main_function.__name__])
            connection.commit()
        print(main_function.__name__)
        print(time3)
        print("ok decorator")
        return result
    # time
    return wrapper
