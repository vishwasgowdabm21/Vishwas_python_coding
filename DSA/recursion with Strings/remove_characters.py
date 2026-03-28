def remove_char(s1,ch):
    if (len(s1)==0 or s1==''):
        return s1
    sa=remove_char(s1[1:],ch)
    
    if s1[0]==ch:
        return sa
    else:
        return s1[0]+ sa
    
s1='abczzz'
ch='z'
print(remove_char(s1,ch)) 