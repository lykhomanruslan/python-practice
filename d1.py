def parsing(filename):
    counts = {}
    try:
        file = open(filename,"r")
        text = file.read()
        file.close()
        words = text.split("#")
        lst=[]
        for word in words:
            clean_word = word.strip().strip("!")
            key = clean_word.lower()
            if len(key)==0:
                continue
            else:
                new=key.split(" ")
                lst.append(new[0])
        for k in lst:
            num=lst.count(k)
            counts[k]=num
        return counts
    except FileNotFoundError:
        return "File not found."

print(parsing("text2.txt"))
