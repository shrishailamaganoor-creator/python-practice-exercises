#to get output
print("hello, user ")
name = input("what is your name?").strip().title()
first, *last = name.split()
print("heyy there ,",end=' ')
print(first)
