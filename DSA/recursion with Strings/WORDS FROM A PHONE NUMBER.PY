keys = {'1':'','2': 'abc', '3': 'def', '4': 'ghi', '5':'jkl', '6': 'ghi','7': 'pars','8': 'tuv', '9': 'wxyz'}
def return_all_words(input):
    if (input==''):
        return ['']##you need one empty string so[''] if you give empty list[] the innerloop never runs so no output
    ans=[]
    smallinput=input[1:]
    smallinputwords=return_all_words(smallinput)
    keyletters=keys[input[0]]
    for mychar in keyletters:
        for words in smallinputwords:
            ans.append(mychar+words)
    return ans
# print(return_all_words('1'))

def letterCombinations(input):
    if (input==''):
        return ['']
    return return_all_words(input)
print(letterCombinations('23'))
