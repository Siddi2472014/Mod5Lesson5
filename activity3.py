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
