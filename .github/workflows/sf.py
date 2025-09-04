# This is a basic workflow to help you get started
ratings = [0] * 24

# 0  I enjoy working with plants/gardening. 
# 1  I enjoy making and understanding graphs.
# 2  I have experience with computers (coding).
# 3  I enjoy learning about illnesses and how people get them. 
# 4  I enjoy building structures, models, legos, etc.
# 5  I am interested in how humans interact with the Earth.
# 6  I use a computer to make drawings or edit pictures.
# 7  I would enjoy doing my project mostly outside. 
# 8  I enjoy taking care of/ feeding animals and being with animals for long periods of time.
# 9  I enjoy learning about memory, learning, and why people do things. 
# 10 I prefer thinking about a problem in my head more than doing work with my hands. 
# 11 I take things apart to see how they work.
# 12 I’m good at math and would do it for fun.
# 13 I am interested in why animals do what they do.
# 14 I would be ok going up and asking lots of people do participate in my project.
# 15 I have the responsibility to take care of something for a long time.
# 16 I would take the time to learn to make an educational game.
# 17 I enjoy coming up with sketches/designs for different things. 
# 18 I am interested in the human body and how people stay healthy.  
# 19 I am interested in the non-living aspects of our world (soil, nature, weather).
# 20 I enjoy building and/or am interested in robots and how they work.
# 21 I want to learn how to code.
# 22 I am interested in the big problems the Earth faces such as climate change and pollution.
# 23 I am interested in learning the concepts of the forces of nature (gravity, magnetism, etc.).

# console input

ratings[0] = input("I enjoy working with plants/gardening. ")
print("")
ratings[1] = input("I enjoy making and understanding graphs. ")
print("")
ratings[2] = input("I have experience with computers (coding). ")
print("")
ratings[3] = input("I enjoy learning about illnesses and how people get them. ")
print("")
ratings[4] = input("I enjoy building structures, models, legos, etc. ")
print("")
ratings[5] = input("I am interested in how humans interact with the Earth. ")
print("")
ratings[6] = input("I use a computer to make drawings or edit pictures. ")
print("")
ratings[7] = input("I would enjoy doing my project mostly outside. ")
print("")
ratings[8] = input("I enjoy taking care of/ feeding animals and being with animals for long periods of time. ")
print("")
ratings[9] = input("I enjoy learning about memory, learning, and why people do things. ")
print("")
ratings[10] = input("I prefer thinking about a problem in my head more than doing work with my hands. ")
print("")
ratings[11] = input("I take things apart to see how they work. ")
print("")
ratings[12] = input("I'm good at math and would do it for fun. ")
print("")
ratings[13] = input("I am interested in why animals do what they do. ")
print("")
ratings[14] = input("I would be ok going up and asking lots of people do participate in my project. ")
print("")
ratings[15] = input("I have the responsibility to take care of something for a long time. ")
print("")
ratings[16] = input("I would take the time to learn to make an educational game. ")
print("")
ratings[17] = input("I enjoy coming up with sketches/designs for different things. ")
print("")
ratings[18] = input("I am interested in the human body and how people stay healthy. ")
print("")
ratings[19] = input("I am interested in the non-living aspects of our world (soil, nature, weather). ")
print("")
ratings[20] = input("I enjoy building and/or am interested in robots and how they work. ")
print("")
ratings[21] = input("I want to learn how to code. ")
print("")
ratings[22] = input("I am interested in the big problems the Earth faces such as climate change and pollution. ")
print("")
ratings[23] = input("I am interested in learning the concepts of the forces of nature (gravity, magnetism, etc.). ")


# process ratings
categories = {}

categories["Plant Science and Animal Science"] = ratings[0] + ratings[8] + ratings[13] + ratings[16]
categories["Computer Science"] = ratings[2] + ratings[6] + ratings[16] + ratings[21]
categories["Medicine/Health and Behavioral Sciences"] = ratings[3] + ratings[9] + ratings[14] + ratings[18]
categories["Engineering"] = ratings[4] + ratings[11] + ratings[17] + ratings[20]
categories["Earth/Environmental"] = ratings[5] + ratings[7] + ratings[19] + ratings[22]
categories["Mathematics and Physics"] = ratings[1] + ratings[10] + ratings[12] + ratings[23]

print("")

print("Suggested category is " + max(categories, key= lambda x: categories[x]))
