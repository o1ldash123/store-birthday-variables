#------list of procedures -----
# declare name variables with input functions
# names : John , Ola , James
# search for their birthday dates 
# type them out in output#
#debug errors

yourName = input('Hello I am Python , What is your name ?')

print('Hello ' , yourName , 'I am glad to meet you')

friend1 = input('Do you have friends ? Please would you like to give me all of their names along with their birthdays starting with the first one ?\n hint : include month and date e.g : D of M . First say his/her name: ')
friend1Birthday = input('and what is ' + friend1 +'`s birthday :' )

friend2 = input('The second one ?')
friend2Birthday = input('and what is ' + friend2 + '`s birthday :')

friend3 = input('do you have another friend ?')
friend3Birthday =  input('and what is ' + friend3 + '`s birthday :')

friend4 = input('anymore friends ?')
friend4Birthday = input('and what is ' + friend4 + '`s birthday :')

friend5 = input('one more friend you know please ?')
friend5Birthday = input('and what is ' + friend5 + '`s birthday :')


print('Alr '+ yourName, 'It is wonderful how many friends you have . You must be a great and loyal friend they have.  \n  *These are the following people and their birthdays \n' + friend1 + ':' + friend1Birthday +
 '\n' + friend2 + ':' + friend2Birthday + '\n' + friend3 + ':' + friend3Birthday + '\n' + friend4 + ':' + friend4Birthday + '\n' + friend5 + ':' + friend5Birthday + '\n')

#resume






