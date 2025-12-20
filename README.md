# PYLATO is a reimaginign of velato, in python
in the fall of 2025 my friends and i attempted to program in Velato and struggled quite heavily. Out struggles led me to here, where i am attemptung to rewrite velato in python.
some of the motifs might be preserved but most will not be :(

for better accesability to musicians trained on relative pitch, many things were remapped to solfedge.

# Pylato 1.0
last updated Dec 17th, 2025

## the technicals
pylato (like velato) reads only from the first voice in a midi file. from this voice it only reads the lowest notes, so far.
IN THE FUTURE i hope to implement reading the first voice from bottom to top.

this works by taking a midi file and turning the first voice into a sequence of numbers, which are half-steps relative to the first note in the 

## Implemented so far:
right now i'm only scanning, parsing, and interpreting these tokens.

* print = `do la so` <- from origional languange 
* values
  * string: `mi fa|fi`
  * number: `mi so`
  * boolean: `mi le|la`
* digits: 
  * `do` 0,
  * `di` 1,`rah` 1,
  * `re` 2,
  * `ri` 3, `me` 3,
  * `mi` 4,
  * `fa` 5,
  * `fi`6, `se` 6,
  * `so` 7,
  * `si`:8,`le` 8,
  * `la` 9,
* endDigit `te|ti` 
* endvalue `te ti`

  valid statements:
``` pseudovelato
print val_string 72 enddigit 105 enddigit 33 endvalue 
print val_number 1234567890 endvalue
print val_boolean (do-fi) endvalue
print val_boolean (so-ti) endvalue
```
output should be:
```aiignore
Hi!
1234567890
False
True
```
### design challenges and problems
since this is essentially decoding an Array, im making the executive descision to make the scanner also parse. there is no parse tree right now. this is imperitive programming at its finest. how are we gonna do blocks and variables in the future? idk.  

## to do
* binary math operators : in the format of `math v1 v2`.
_in this format, we know all of these operators shhould be followed by 2 val_somethings_
  * addition `so se|so|si me|mi` 
  * subtracton `so se|so|si rah|re`
  * multiplication `so se|so|si so`
  * division `so se|so|si fa|fi`
  * modulo `so se|so|si le|la`
  * x toPowerOf y `so ti|te rah|re`
  * x log y `so ti|te me|mi`
* var_name `do me`
* assign (<-) `do le`
* value:
  * variable `mi re|rah`
```aiignore
varname 18374 endvalue <- addition val_number 3 endvalue val_number 4 endvalue 
print val_variable 18374 endvalue
```
out:
```aiignore
7
```
_bugs to deal with: undefined variable being called with variable_ 

### logical operators:
unary:
* NOT `re|rah so`

binary: _still in `op val1 val2` format..._
* EQUALT0 (==) `re|rah re|rah`
* GREATERTHAN > `re|rah me|mi`
* LESSTHAN < `re|rah fa|fi`
* AND `re|rah le|la`
* OR `re|rah te|ti`
```aiignore
print val_string 33 endvalue EQUALT0 val_number 33 endvalue
print val_boolean me endvalue EQUALTO val_boolean mi endvalue

print val_boolean fi endvalue AND print boolean fa endvalue
```
out:
```aiignore
FALSE <-- pylato is strongly typed
TRUE

False
```

### control 
if and while are functions that check for a boolean condition.
* if `do mi so`
* while `do mi mi`

else can be attached to an if. it should not exist alone.
* else `do mi la`
then 
* then `do mi fa` <- new!! 
```
varname 0 endvalue <- val_number 0 endvalue
if AND (true false) then (variable 0 endvalue <- variable 0 endvalue ADDITION number 4 endvalue)
else if true OR false then 0 <- 0 + 2
else 0 <- 0 + 1

print variable 0

while true then { print variable 18374 endvalue print string 33 endvalue }
```
out:
```aiignore
3
7!7!7!....
```
## changing the root note

## function definiton, blocks (for more complex conditions)
* define function `do la mi|me`
