Python 3.15.0a5 (v3.15.0a5:d51cc01c197, Jan 14 2026, 10:47:57) [Clang 17.0.0 (clang-1700.6.3.2)] on darwin
Enter "help" below or click "Help" above for more information.
a={"name":"somu","city":"vja","mail":"somugelli7@gmail.com"}
a.get("name")
'somu'
a.copy()
{'name': 'somu', 'city': 'vja', 'mail': 'somugelli7@gmail.com'}
a.clear()
a
{}
b={}
b.update({"mobile number":9182476587})
b
{'mobile number': 9182476587}
>>> len(b)
1
>>> a={"year":2005,"month":"may","date":31}
>>> a={"name":"somu","year":2005,"month":05}
SyntaxError: leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers
>>> a={"name":"somu","year":2005,"month":5}
>>> print(a)
{'name': 'somu', 'year': 2005, 'month': 5}
>>> a={"name":"somu","year":2005,"month":5,"name":"somu"}
>>> print(a)
{'name': 'somu', 'year': 2005, 'month': 5}
>>> a={"name":"somu","year":2005,"month":5,"name1":"somu"}
>>> print(a)
{'name': 'somu', 'year': 2005, 'month': 5, 'name1': 'somu'}
>>> 
>>> #passing no of values ins ingle key
>>> a={"idnos":[10,20,30],"names":["somu","lahari","saipallavi"]}
>>> print(a)
{'idnos': [10, 20, 30], 'names': ['somu', 'lahari', 'saipallavi']}
>>> a.keys()
dict_keys(['idnos', 'names'])
>>> a.values()
dict_values([[10, 20, 30], ['somu', 'lahari', 'saipallavi']])
>>> a.items()
dict_items([('idnos', [10, 20, 30]), ('names', ['somu', 'lahari', 'saipallavi'])])
