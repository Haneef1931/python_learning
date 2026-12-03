try:
 f = open('currupt_file')
    #if f.name == 'currupt_file.py':
        #raise Exception
except FileNotFoundError as b:
    print(b)
except Exception as b:
    print('Error!')
else:
    print(f.read())
    f.close()
finally: 
    print( "Executing Finally...")
