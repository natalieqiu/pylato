from enum import Enum, auto

def auto_enum(name, members):
    return Enum(name, {member: auto() for member in members})

class Solfedge_in_Halfsteps(Enum):
    DO = 0
    DI_RAH = 1
    RE = 2
    RI_ME = 3
    MI = 4
    FA = 5
    FI_SE = 6
    SO = 7
    SI_LE = 8
    LA = 9
    LI_TE = 10
    TI = 11

class Token(Enum):
    PRINT = DO RE MI