Python 3.15.0a5 (v3.15.0a5:d51cc01c197, Jan 14 2026, 10:47:57) [Clang 17.0.0 (clang-1700.6.3.2)] on darwin
Enter "help" below or click "Help" above for more information.
>>> #dict{}
>>> a={"name":"somu","year":2005}
>>> a
{'name': 'somu', 'year': 2005}
>>> a.keys()
dict_keys(['name', 'year'])
>>> #values
>>> a.values()
dict_values(['somu', 2005])
>>> #items
>>> a.items()
dict_items([('name', 'somu'), ('year', 2005)])
>>> #acseesing
>>> a("name")
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    a("name")
TypeError: 'dict' object is not callable
>>> a["name"]
'somu'
>>> #update
>>> a={"name":"somu","year":2005}
>>> a.update({"mailid":"somugelli7@gmail.com"})
>>> a
{'name': 'somu', 'year': 2005, 'mailid': 'somugelli7@gmail.com'}
>>> a.update({mailid":somugelli7@gmail.com","percent":70})
SyntaxError: invalid syntax
>>> a.update({"mailid":somugelli7@gmail.com","percent":70})
...           
SyntaxError: unterminated string literal (detected at line 1)
a.update({"mailid":somugelli7@gmail.com",percent:70"})
          
SyntaxError: invalid syntax. Perhaps you forgot a comma?
a.update({"mailid":"somugelli7@gmail.com","percent:70"})
          
SyntaxError: ':' expected after dictionary key
a.update({"mailid":"somugelli7@gmail.com","percent":70})
          
a
          
{'name': 'somu', 'year': 2005, 'mailid': 'somugelli7@gmail.com', 'percent': 70}
#setdefault
          
a={"time":6,"hour":12}
          
a
          
{'time': 6, 'hour': 12}
a.setdefault()
          
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    a.setdefault()
TypeError: setdefault expected at least 1 argument, got 0
a.setdefault(12)
          
a
          
{'time': 6, 'hour': 12, 12: None}
#pop
          
a={"colour":"black","food":"biryani","entertainment":"movie"}
          
a.pop("food")
          
'biryani'
a.popitem()
          
('entertainment', 'movie')
