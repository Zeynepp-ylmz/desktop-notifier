from notifypy import Notify
import time



def func():
    notification = Notify()
    notification.title=input("Enter the title: ")
    notification.body=input("Enter the body: ")

    for _ in range(2):
        notification.send()
        time.sleep(1)


if __name__=="__main__":
    func()