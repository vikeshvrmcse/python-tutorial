# str="Cut"
n=2
# strs=str[n:]+str[:n]
# print(strs)

lst="Cyber security is protect assets like computer, laptop, mobiles, servers, firewalls etc.".split()
rotate_lst=lst[n:]+lst[:n]

rotate_lst=" ".join(rotate_lst)
print(rotate_lst)