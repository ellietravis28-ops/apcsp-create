def the_different_notes (note):
   thisdict = {
    "C"  : 0,
    "C#" : 1,
    "Db" : 1,
    "D"  : 2,
    "D#" : 3,
    "Eb" : 3,
    "E"  : 4,
    "F"  : 5,
    "F#" : 6,
    "Gb" : 6,
    "G"  : 7,
    "G#" : 8,
    "Ab" : 8,
    "A"  : 9,
    "A#" : 10,
    "Bb" : 10,
    "B"  : 11
    }
   return thisdict[note]


mylist = [
           "C", "C#", "Db", "D", "D#", "Eb", 
           "E", "F", "F#", "Gb", "G", "G#",
           "Ab", "A", "A#", "Bb", "B"
           ]

  
print("When typing notes they need to be uppercase, and sharp is adding (#) and flat is adding (b) no spaces")
your_octive = int(input("What octive is your highest note in: "))


while True:
    your_note = input("What is your highest note: ")
    if your_note in mylist:
       your_pitch = the_different_notes(your_note)
       break
    else:
        print("note does not work")
        continue


your_note_num = your_pitch + (your_octive * 12)


#this code was generated using Copilot
items =[]
song_num = 0
while True:
    song_name = input("(press Enter to finish) Enter song name " + str(song_num + 1) + ": ")
    if song_name.lower() == "":
       break
    song_num += 1
    octive = int(input("Enter the Octive: "))
    while True:
        highest_note = input("Enter the highest note in the song: ")
        if highest_note not in mylist:
            print("NOTE DOES NOT WORK")
            continue
        else:
            break
    note_num = the_different_notes(highest_note) + (octive * 12)
    if note_num > your_note_num:
       above_range = True
    else:
      above_range = False
    items.append([song_name, note_num, above_range])


#this code was generated using Copilot
for song in items:
    if song[2]:
        print(song[0] + " - Above your range")
    else:
        print(song[0] + " - In your range")


print(str(song_num) + " songs in list")

