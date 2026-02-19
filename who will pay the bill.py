import random
print("Hello guys welcome to the bill pay game")
print("We have a random name programme so let see who is going to give u the treat by paying the bill")
friends=["Alice","Bob","charlie","David","emanuel"]
first_name=friends[0]
second_name=friends[1]
third_name=friends[2]
fourth_name=friends[3]
fifth_name=friends[4]
random_number=random.randint(1,5)
if random_number==1:
    print(first_name)
elif random_number==2:
    print(second_name)
elif random_number==3:
    print(third_name)
elif random_number==4:
    print(fourth_name)
else:
    print(fifth_name)
print("congratulation you are going to pay the bill")