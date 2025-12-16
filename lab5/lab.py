#РЕГУЛЯРНЫЕ ВЫРАЖЕНИЯ

import re


res = re.search("Meow", "gyugfbjrhnu3oMeowMeowfoiegnug3gi4h")
print(res)
print(dir(res)) #все методы и атрибуты объекта
print(res.end())
print(res.group()) #выводит что нашел
print(res.string)

res = re.findall("Bark", "hukhoijiBArkBarkihiuBarkhnk")
print(res)

res = re.finditer("Bark", "hukhoijiBArkBarkihiuBarkhnk")
print(res)
print(next(res))
print(next(res))
#print(next(res))

res = re.match("KuKu", "KuKuhuvyvhjKuhiubnKukukokoKuku")
print(res)

res = re.fullmatch("KuKu", "KuKuhuvyvhjKuhiubnKukukokoKuku")
print(res)

res = re.escape("http://www.python.org\n") #делает экранирование \\
print(repr(res))

res = re.escape("bark\\n") # bark\n
print(len(res))

res = re.search("meow\\n", "meow\\nlala") # meow(\n) meow\n
res = re.search(r"meow\\n", "meow\\nlala")

res = re.split("meow", "uyghjbmjkmeowyyghjkl")
print(res)

res = re.sub("meow", "kuku", "ytui77yghmeowmeow;oik;mljh")
print(res)

pattern = re.compile("[eq]{2}m") #быстрее


res = re.findall(r"M.ow", "MiowooooooooMeow")#1 any symbol
print(res)

res = re.findall(r"M[ai]ow", "MiowooooooooMeow")#any of [] symbols
print(res)

res = re.findall(r"M[a-iA-Z]ow", "MiowooooooooMeow")#any of [] symbols
print(res)

res = re.findall(r"2\w", "hgvbmj2Tydhgyr2 estgfhyt2_yuhjg")# A-Za-z0-9_
print(res)

res = re.findall(r"2\W", "hgvbmj2Tydhgyr2 estgfhyt2_yuhjg2*")# all but A-Za-z0-9_
print(res)

res = re.findall(r"2\d", "hgvbmj2Tydhgyr23 estgfh89yt2_yuhjg")# 0-9
print(res)

res = re.findall(r"2\s", "hgvbmj2   Tydhgyr2 estgfhyt2\n_yuhjg")# \n \t ' ' 
print(res)

res = re.findall(r"\b\w+", "meow, dsadast lala")# word`s end divider
print(res)

#repeaters
res = re.findall("m*eo", "meowmeowm8owp[mmmmmmmmeo]eo")# repeat for 0+ times
print(res)

res = re.findall("m.*eo", "meowmeowm8owp[mmmmmmmmeo]miiiiiiiiiiiiiiiiiiiiiiiiiiiiieolollololooooloolololo")# any symbol repeat for 0+ times(the biggest one)
print(res)

res = re.findall("m.*?eo", "meowmeowm8owp[mmmmmmmmeo]miiiiiiiiiiiiiiiiiiiiiiiiiiiiieolollololooooloolololo")# repeat for 0+ times(by parts)
print(res)

res = re.findall("m+eo", "meowmeowm8owp[mmmmmmmmeo]miiiiiiiiiiiiiiiiiiiiiiiiiiiiieolollololooooloolololo")# repeat for 1+ times
print(res)

res = re.findall("m?eo", "meowmeowm8owp[mmmmmmmmeo]eoeoeoeommmeo")# repeat for 0-1 times
print(res)

res = re.findall(r"m{2,6}eo", "meowmeowm8owp[mmmmmmmmeo]eoeoeoeommmeo")# repeat for 0+ times
print(res)

#чередования
res = re.findall("eow|Meow|Beow", "BarkeowMeowBeowhgcvjdmb,sm") #or or
print(res)

res = re.findall(r"\d{2}\.\d{2}\.(\d{4})", "ttygukeiuui 10.09.2007 uuuu 13.06.2100") #print only () group
print(res)

res = re.findall(r"^M\w*\s", "Meow  hkdfjl;skdjf Meow")
print(res)

