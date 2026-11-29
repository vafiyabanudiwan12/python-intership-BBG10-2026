# read imput.txt and copy its contents
with open("my_story.txt","r")as source:
 content = source.read()
 
# write contents into copy.txt
with open("copy.txt", "w")as destination:
 destination.write(content)
print("file copied successfully!")
