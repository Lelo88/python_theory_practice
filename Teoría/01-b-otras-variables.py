#strings

curso = 'Curso de Python'
nivel = 'principiante'
print(curso)
print(nivel)

# Esto es un texto, no es un nùmero
print(curso + ": " + nivel)

#booleanos
es_divertido = True
esta_lloviendo = False

print(esta_lloviendo)
print(es_divertido)

# podemos conocer tambien el tipo de dato que estamos utilizando
print(type(esta_lloviendo))
print(type(curso))
print(type(nivel))

# En python, todas las variables son un tipo de objeto

## tambien se pueden ver los tipos 

developer = 'Devin'
print(type(developer))

my_float_var = 4.50
print(type(my_float_var))  # <class 'float'>

my_string_var = 'hello'
print(type(my_string_var))  # <class 'str'>

my_boolean_var = True
print(type(my_boolean_var))  # <class 'bool'>

my_set_var = {7, 'hello', 8.5}
print(type(my_set_var))  # <class 'set'>

my_dictionary_var = {'name': 'Alice', 'age': 25}
print(type(my_dictionary_var))  # <class 'dict'>

my_tuple_var = (7, 'hello', 8.5)
print(type(my_tuple_var))  # <class 'tuple'>

my_range_var = range(5)
print(type(my_range_var))  # <class 'range'>

my_list = [22, 'Hello world', 3.14, True]
print(type(my_list)) # <class 'list'>

my_none_var = None
print(type(my_none_var))  # <class 'NoneType'>

## se puede verificar la instancia de un tipo

account_balance = '12'
print(isinstance(account_balance, int)) # False