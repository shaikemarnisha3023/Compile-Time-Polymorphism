class andhra():
   def name(self):
      print("Marnisha is her name")
   def salary(self):
      print("50000 is her salary")
   def age(self):
      print("20 is her age")
class chennai():
   def name(self):
      print("Nakshthra is her name")
   def salary(self):
      print("60000 is her salary")
   def age(self):
      print("21 is her age")
class ooty():
   def name(self):
      print("Mounika is her name")
   def salary(self):
      print("70000 is her salary")
   def age(self):
      print("22 is her age")

      
def fun(obj):
   obj.name()
   obj.salary()
   obj.age()
   
obj_state1=andhra()
obj_state2=chennai()
obj_state3=ooty()
fun(obj_state1)
fun(obj_state2)
fun(obj_state3)

















