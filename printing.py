#solfedge to halfsteps
from array import array

S2H = {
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
#HALFSTEPS to pseudovelato, but using solfedge for human readability
H2pV = {
    (S2H['DO'], S2H['LA'], S2H['SO']) : "print",

    # value tokens
    (S2H['MI'], S2H['FA']) : "val_string",
    (S2H['MI'], S2H['FI']) : "val_string",

    (S2H['MI'], S2H['SO'] ): "val_number",
    (S2H['MI'] , S2H['LE']) : "val_boolean", # NEW
    (S2H['MI'] , S2H['LA']) : "val_boolean", # NEW

}
H2valueEndSeqs = {
    (S2H['TI']): "endDigit",
    (S2H['TE']): "endDigit",
    (S2H['TE'], S2H['TI']): "endvalue",
}

##
#given an array of hapfsteps (numbers 0-11) we greedily take numbers... UNLESS it is a val_something.
    #if thats the case we pass it into parseValue()
def parseSequence(arr):
    # tokenSequence is a new array
    i=0
    end = len(arr)
    tokens =[]
    while i < end:
        token = grabNextToken(arr[i: end] )
        if token is None:
            #throw error
            exit(1)
        if token.rfind("val_") != -1:
            #then we know our next few values will be a value
            #throw subarray into value
            parseValue(arr[i + token[0] : end])
        #else, we found a valid token. which for now is just print. add it to token array.

        i += token[0]
        tokens.append(token[1])

    return tokens

def grabNextToken(subarray):
    # greedily look for the next token

    # return length of tuple (how much to move index by) and the token value
    return (-1, "error")

def parseBoolean(arr):
    ## parse the value, and return the length of the value (how much to move index by)
    #easiest one. just check start of seq and ignore til end

    return (-1, "unparsable")
def parseNumber(arr):
    ## parse the value, and return the length of the value (how much to move index by)
    # second easiest. split among ti or te and then grab the didgets.
    splitarr = arr.split("10").split("11")

    ####so.... string add digits, then convert to number?

    return (-1, "unparsable")

def parseString(arr):
    ## parse the value, and return the length of the value (how much to move index by)
    #like numbers but ord every digit

    return (-1, "unparsable")
