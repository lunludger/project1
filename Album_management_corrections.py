
class Album():
    # constructor
    def __init__(self, album_name, number_of_songs, album_artist):
        # initialise an Album object
        self.album_name = album_name
        self.number_of_songs = number_of_songs
        self.album_artist = album_artist
        
    def __str__(self):
        # A string method that returns a string that represents an Album object
        # in the following format (album_name, album_artist, number_of_songs)
        return(f"{self.album_name}, {self.album_artist}, {self.number_of_songs}")
    
    # display albums
    def display_albums(albums):
        for album in albums:
            print(album)
            
    def sort_number_of_songs(albums):
        albums.sort(key=lambda album: album.number_of_songs)
        print("\nAlbums sorted by number of songs:")
        display_albums(albums)
        
    def swap_positions(albums, position1, position2):
        albums[position1 - 1], albums[position2 - 1] =(
            albums[position2 - 1],
            albums[position1 - 1],
        ) 
        print(f"\nAlbums after swapping positions {position1} and {position2}")
        display_albums(albums) 
        
    def find_index(albums, album_name):
        for index, album in enumerate(albums):
            if album.album_name == album_name:
                print(f"nIndex of '{album_name}' in the list: {index}")              
    
    # create a new list object called album1, add five album objects to it and print out the list
    album1 = [Album("Album1", 12, "Artist1"),
              Album("Album2", 18, "Artist2"),
              Album("Album3", 16, "Artist3"),
              Album("Album4", 10, "Artist4"),
              Album("Album5", 20, "Artist5"),
             ]
    
    # print out album1
    print(album1)
    
    album2 = [Album("Album6", 12, "Artist1"),
              Album("Album7", 18, "Artist2"),
              Album("Album8", 16, "Artist3"),
              Album("Album9", 10, "Artist4"),
              Album("Album10", 20, "Artist5"),
             ]
    
    print("Album 1:")
    display_albums(album1)
    
    sort_number_of_songs(album1)
    
    swap_positions(album1, 1, 2)
    
    print("\nAlbum2 : ")
    display_albums(album2)
    
    album2.extend(album1)
    print("\nAlbum 2 after copying Album 1 into it:")
    display_albums(album2)
    
    album2.extend(
        [Album("Dark side of the Moon", "Pink Floyd", 9),
         Album("Oops!... I did it again", "Britney Spears", 16),
        ]
    )
    
    album2.sort(key=lambda album: album_name)
    print("\nAlbum 2 sorted alphabetically:")
    display_albums(album2)
    
    find_index(album2, "Dark Side of the Moon")
    
            