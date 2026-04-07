#Polymorphism is where you have 2 classes and the functions in 1 of the classes have to be the EXACT same as the others in the class. However, info in the function can be changed/altered but ame of the function must remain the same. At the end, without claaing the funtions yet, you can use a for loop, (for i in [class_1],[class_2]): and then call yuor functions under that to directly print the lines of codes. POLYMORPHISM IS ONLY TRULY ACHIEVED WHEN THE FUNCTIONS IN THE 2 CLASSES ARE THE SAME INCLUDING THE SPELLING.
class India:
    def language_spoke(self):
        print("Hindi is the most widely spoken language in India.")
    def capital(self):
        print("New Delhi is the capital of India.")
    
class USA:
    def language_spoke(self):
        print("English is the most widely spoken language in the USA.")
    def capital(self):
        print("Washington D.C. is the capital of the USA.")
ind=India()
us=USA()
for i in (ind,us):
    i.language_spoke()
    i.capital()    
