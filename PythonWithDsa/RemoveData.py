class Goal:
    def __init__(self, gname):
        self.gname=gname
        self.next=None
class GoalConnection:
    def __init__(self):
        self.connection=None
    def showConnection(self):
        main=self.connection
        while main is not None:
            print(f"Goal Name: {main.gname}")
            main=main.next
        print("==========================")
    def ConnectGoal(self,gname):
        goal=Goal(gname)
        goal.next=self.connection
        self.connection=goal
    def breakConnection(self, deletegoal):
        deleteconn=self.connection
        if deleteconn.gname==deletegoal:
            self.connection=deleteconn.next
            deleteconn=None
            return
        while deleteconn is not None:
            if deleteconn.gname==deletegoal:
                break
            prev=deleteconn
            deleteconn=deleteconn.next
            if deleteconn==None:
                return
        prev.next=deleteconn.next
        deleteconn=None
gn=GoalConnection()
gn.ConnectGoal("Engineer")
gn.ConnectGoal("Scientist")
gn.ConnectGoal("AghoriBaba")
gn.ConnectGoal("TimePassBaba")
gn.ConnectGoal("ChutiaBaba")
gn.showConnection()
gn.breakConnection("ChutiaBaba")
gn.showConnection()
gn.breakConnection("AghoriBaba")
gn.ConnectGoal("Mathemetician")
gn.ConnectGoal("Doctor")
gn.breakConnection("Engineer")
gn.showConnection()