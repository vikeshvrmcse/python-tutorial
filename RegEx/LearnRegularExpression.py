#Read ---> Eval ---> Print ---> Loop
def search(pat, txt):
    M=len(pat)
    N=len(txt)
    for i in range(N-M+1):
        j=0
        for j in range(0, M):
            if txt[i+j]!=pat[j]:
                break
        if j==M-1:
            print(f"Pattern matched index at {i}")
text='''
HI, today is 17-Apr-2021, yesterday was 16-Apr-2021 and tomorrow will be 180Apr02921. 
My schedule is free on 26-04-2021, 06.05.2021 and 16/Jun/2021.
you can reach out to me at myname202@dummy.com or ask_help@demo.net & conference@demo.co.in
You can also call me at one of the following no's +6032-007 1212, +6099.100 3344, 017-9998800 etc.
''' 
import re
def extractPhoneNo(pat, txt):
    obj=re.compile(pat)
    matched=obj.finditer(txt)
    return matched
pat=r'(\+\d)?\d{3}[-.]\d{3}\s?\d{4}'
for i in extractPhoneNo(pat, text):
    print(i.group())

def extractEmail(pat, txt):
    compile_email_pattern=re.compile(pat)
    matched=compile_email_pattern.finditer(txt)
    return matched


pat=r'\w+@[a-z]+(\.[a-z]{2,3})+'
for i in extractEmail(pat, text):
    print(i.group())

pat=r'\d{2}[-./]([a-zA-Z]{3}|\d{2})[-./]\d{4}'
for i in extractEmail(pat,text):
    print(i.group())


information='''
The first textual mention of astronomical concepts comes from the Vedas,
religious literature of India.[85] According to Sarma (2008): 
"One finds in the Rigveda intelligent speculations about the 
genesis of the universe from nonexistence, the configuration of the universe, 
the spherical self-supporting earth, and the year of 360 days divided into 12 
equal parts of 30 days each with a periodical intercalary month.
'''

# if __name__=='__main__':
#     txt='BDOGCATDOG'
#     pat='DOG'
#     search(pat,txt)

import re
print(dir(re))

