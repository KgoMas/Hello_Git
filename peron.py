class Person:
    def _init_(self):
        pass
        
    def setName(self, name):
        self.__name = name
    
    def getName(self):
        return self.__name
    
    def setSurname(self, surname):
        self.__surname = surname
    
    def getSurname(self):
        return self.__surname
    
    def printName(self):
        print(f"Your name is {self._name} {self._surname}")