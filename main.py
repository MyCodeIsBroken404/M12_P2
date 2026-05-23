class User:
    def __init__(self,first_name,last_name):
        self.__first_name = first_name
        self.__last_name = last_name

    def greet_user(self):
        return f'Halo {self.__first_name}'
    
    def describe_user(self):
        return f"Nama depan: {self.__first_name}\nNama Belakang: {self.__last_name}"

class Admin(User):
    __privileges = ['Tambah Post','Hapus Post','Melarang User']
    def __init__(self,first_name, last_name):
        super().__init__(first_name, last_name)
    
    @classmethod
    def show_privileges(cls):
        return ",".join(cls.__privileges)
    
    def describe_user(self):
        return super().describe_user() +"\nPrivileges: "+ self.show_privileges()

class Restaurant:
    def __init__(self,name,cuisine_type):
        self.name = name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        return f"Nama restaurant:{self.name}\nCuisine type:{self.cuisine_type}"
    
    def open_restaurant(self):
        return f"Restaurant {self.name} is open"

class IceCreamStall(Restaurant):
    def __init__(self, name, cuisine_type, flavors: list):
        super().__init__(name, cuisine_type)
        self.flavors = flavors if isinstance(flavors,list) else []

    def show_flavors(self):
        return f'Flavors: {",".join(self.flavors)}'
    
    def describe_restaurant(self):
        return super().describe_restaurant() + f"\n{self.show_flavors()}"


obj1 = IceCreamStall('Mixue','Ice Cream and Drinks',['chocolate','vanilla','strawberry'])
obj1_describe = obj1.describe_restaurant()
obj1_flavors = obj1.show_flavors()
print(obj1_describe)

obj2 = Restaurant('Nasi Padang','Indonesian Foods')
obj2_describe = obj2.describe_restaurant()
obj2_open = obj2.open_restaurant()
print(obj2_describe)
print(obj2_open)

user1 = User('Alpha','Beta')
print(user1.greet_user())
print(user1.describe_user())

user2 = Admin('Charlie','Delta')
print(user2.greet_user())
print(user2.describe_user())
print(user2.show_privileges())