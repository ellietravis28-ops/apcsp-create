# books = [
#     ["Song 1", 100],
#     ["Song 2", 300],
#     ["Song 3", 700],
#     ["Song 4", 200]
#     ]
   
# short_books = []
   
# for book_pages in books:
#     title = book_pages[0]
#     pages = book_pages[1]
#     if pages < 500:
#         short_books.append(book_pages)

# print(short_books)

# # #(Song name, how many notes it is above b)

# song_num = int(input("Number of songs: "))

print("When typing notes they need to be uppercase, and sharp is adding (#) and flat is adding (b) no spaces")

def the_different_notes (note):
   thisdict = {
      "B" : 1,
      "A#" : 2,
      "Bb" : 2,
      "A" : 3,
      "G#" :4,
      "Ab" : 4,
      "G" : 5,
      "F#" : 6,
      "Gb" : 6,
      "F" : 7,
      "E" : 8,
      "D#" : 9,
      "Eb" : 9,
      "D" : 10,
      "C#" :11,
      "Db" : 11,
      "C" : 12,
    }
   return thisdict[note]
  
   

# print( the_different_notes()[note])




items =[]
song_num = 0
# done_entering = False
while True:
    song_name = input("(press Enter to finish) Enter song name " + str(song_num) + ": ")
    if song_name.lower() == "":
       break
    song_num += 1
    highest_note = input("Enter the highest note in the song ")
    if highest_note not in [
        "B", "A#", "Bb", "A", "G#", "Ab",
        "G", "F#", "Gb", "F", "E",
        "D#", "Eb", "D", "C#", "Db", "C"
        ]:
       print("note does not work")
       continue

    note_num = the_different_notes(highest_note)
   
    items.append([song_name, note_num])
   


for song in items:
   print(song[0], "-", song[1])
# print(items)
# print(note_num)


print(str(song_num) + " songs in list")

# for songs in range (song_num):
#  hello = 1



# items = []

# while True:
#    value = input("Enter an item (press Enter to finish): ")

#    if value.lower() == "":
#       break
   
#    items.append(value)

# print(items)



# songs = ["hi"]

# songs 


# print(str(song_num))


# # of songs above range
# list of songs similar
# Input- how many songs there are
# List- Songs similar to this range 
# Function- tell me how many songs would be above my range
# Selection- if it is above my range or not
# Sequencing
# Iteration
# Output 
# Porcedure

# Input
# List
# Function
# Selection
# Sequencing
# Iteration
# Output 
# Porcedure