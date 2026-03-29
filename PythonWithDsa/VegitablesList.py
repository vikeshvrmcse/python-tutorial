class Vegitable:
    def __init__(self, vegitable_name):
        self.vegitable_name=vegitable_name
        self.next=None
class VegitableOperation:
    def __init__(self):
        self.start_vegitables=None
    def collect_vegitables(self,vname):
        vegitable=Vegitable(vname)
        if self.start_vegitables is None:
            self.start_vegitables=vegitable
        help=self.start_vegitables
        while help.next is not None:
            help=help.next
        help.next=vegitable
        vegitable.next=None        
        
    def vegitable_list(self):
        start=self.start_vegitables
        while start is not None:
            print(f"Vegitables Name: {start.vegitable_name}")
            start=start.next
vgname=VegitableOperation()
vgname.collect_vegitables("v1")
vgname.collect_vegitables("v2")
vgname.collect_vegitables("v3")
vgname.vegitable_list()

        