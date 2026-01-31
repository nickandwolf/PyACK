from lib.bearlibterminal import terminal

class Character:
    def __init__(self, name, profession = None, attributes = None):
        if profession is None:
            print("POOP")
        #something about cycling through each class
            
        if attributes is None:
            self.attribute = Attributes()
        else:
            self.attribute = attributes

#don't worry about attribute changes yet, take it slow
class Attributes:
    def __init__(self, strength=9, dexterity=9, constitution=9, intellect=9, will=9, charisma=9):
        self.strength = strength
        self.dexterity = dexterity
        self.constitution = constitution
        self.intellect = intellect
        self.will = will
        self.charisma = charisma
    
    def GetStrengthMod(self):
        return GetModifier(self.strength)
        
    def GetDexterityMod(self):
        return GetModifier(self.dexterity)
        
    def GetConstitutionMod(self):
        return GetModifier(self.constitution)
        
    def GetIntellectMod(self):
        return GetModifier(self.intellect)
        
    def GetWillMod(self):
        return GetModifier(self.will)
        
    def GetCharismaMod(self):
        return GetModifier(self.charisma)
    
    def GetModifier(self, attr):
        match(attr):
            case 3:
                return -3
            case 4 | 5:
                return -2
            case 6 | 7 | 8:
                return -1
            case 9 | 10 | 11 | 12:
                return 0
            case 13 | 14 | 15:
                return 1
            case 16 | 17:
                return 2
            case 18:
                return 3
            case _:
                return -99

class CharacterClass:
    def __init__(self):
        pass

class Level0(CharacterClass):
    def __init__(self):
        pass

#fix description to be mandatory
class Proficiency:
    def __init__(self, name, general=True, description=None):
        self.name = name
        self.general = general
        self.description = description



def main():
    # Open the terminal window
    terminal.open()

    # Optional: Configure the window title and size
    # The configuration system uses a key: value format
    terminal.set("window.title='BearLibTerminal Python Example'")
    terminal.set("window.size=40x15")

    # Print text at coordinates (1, 1) (x, y)
    terminal.printf(1, 1, 'Hello, world!')

    # Refresh the display to show the changes
    terminal.refresh()

    # Wait until the user presses a key or closes the window
    # terminal.read() returns the key code of the key pressed
    # TK_CLOSE is a special code for the window close event
    while terminal.read() != terminal.TK_CLOSE:
        pass

    # Close the terminal window when the loop finishes
    terminal.close()

if __name__ == "__main__":
    main()