from enum import Enum, auto

def auto_enum(name, members):
    return Enum(name, {member: auto() for member in members})

V = { # V for velato and to make my typing life easier
    'DO' : 0,
    'DI' : 1,'RAH' : 1,
    'RE' : 2,
    'RI' : 3, 'ME' : 3,
    'MI' : 4,
    'FA' : 5,
    'FI': 6, 'SE' : 6,
    'SO' : 7,
    'SI':8,'LE' : 8,
    'LA' : 9,
    'LI':10, 'TE' : 10,
    'TI' : 11

}
inv_V = {halfsteps : solfedge for solfedge, halfsteps in V.items()}

TokenType = auto_enum('TokenType', [
   'UNDEFINED',   # Undefined

   'VAR', 'IDENTIFIER',  # and identifiers
    'NUM', 'STRING', 'BOOLEAN_FALSE', 'BOOLEAN_TRUE', # Types

   'START_BLOCK', 'END_BLOCK', # {} blocks of code AND groups of numbers
   'START_GROUP', 'END_GROUP',  # () FOR BOOLEANS ONLY
   #'COMMENT', # Whatever you put between these count???

   'PRINT', 'CHANGE_ROOT', #BUILTIN
    'FUNCTION'
])


TokenDef = {
    (V['DO'], V['RE']) : TokenType.CHANGE_ROOT,

    (V['DO'], V['LA'], V['SO']) : TokenType.PRINT,
    (V['DO'], V['LA'], V['MI']) : TokenType.FUNCTION, # NEW

    (V['MI'] | V['ME'], V['SO']|V['MI']| V['ME'] ) : TokenType.NUM, # so many alternate definitions. We do need to support type declarations
    # because even though we're transforming to Python, we still need to parse the numbers into ask you depending on whether it's number or characters.
    (V['MI'] | V['ME'], V['FI']|V['FA'] ) : TokenType.STRING,
    (V['MI'] | V['ME'], V['LA']|V['LE']) : TokenType.BOOLEAN_FALSE, # NEW
    (V['MI'] | V['ME'], V['TI']| V['TE'] ) : TokenType.BOOLEAN_TRUE, # NEW

}
# WHAT IF. we change numbers so 0-9 are exactly that and then TI or TE ends the digit? so

### given an array of solfedge we want to parse it then look up the token.
def parseTokenFromSolfedge(solfedge_list):
   # Convert input list to corresponding enum members
   try:
      steps = tuple(V[name] for name in solfedge_list)
   except KeyError as e:
      raise ValueError(f"{e} is not a valid solfedge")

   # Try to look up the tuple in TokenDef
   token = TokenDef.get(steps)
   if token is not None:
      return token

   # Optionally, try single-member lookup if the input is a single solfedge
   if len(steps) == 1:
      token = TokenDef.get(steps[0])
      if token is not None:
         return token

   # Not found
   return TokenType.UNDEFINED


def parseTokenFromHalfsteps(halfsteps):
   try:
      solfedge_names = [inv_V[num] for num in halfsteps]
   except KeyError as e:
      raise ValueError(f"Unknown halfstep value: {e}")
   return parseTokenFromSolfedge(solfedge_names)

def tokenize_solfedge_sequence(solfedge_list):
    # Convert solfedge names to enum members
    try:
        steps_list = [V[name] for name in solfedge_list]
    except KeyError as e:
        raise ValueError(f"Unknown solfedge name: {e}")

    # Prepare definition lengths (longest first for greedy match)
    definition_lengths = sorted({len(k) if isinstance(k, tuple) else 1 for k in TokenDef.keys()}, reverse=True)

    tokens = []
    i = 0
    n = len(steps_list)
    while i < n:
        match_found = False
        for length in definition_lengths:
            if i + length > n:
                continue
            window = tuple(steps_list[i:i+length])
            # Try tuple match
            if window in TokenDef:
                tokens.append(TokenDef[window])
                i += length
                match_found = True
                break
            # Try single-member match (for length==1)
            if length == 1 and steps_list[i] in TokenDef:
                tokens.append(TokenDef[steps_list[i]])
                i += 1
                match_found = True
                break
        if not match_found:
            # If no match found for current position, append None or raise error
            tokens.append(None)
            i += 1
            # Or: raise ValueError(f"Unmatched solfedge at position {i}: {solfedge_list[i]}")
    return tokens

print(tokenize_solfedge_sequence(['DO', 'LA', 'SO', 'MI', 'FA']))
print(parseTokenFromSolfedge(['RE']))
print(parseTokenFromSolfedge(['RI']))
print(parseTokenFromHalfsteps([3]))