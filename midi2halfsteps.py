import mido
import sol2token
from sol2token import parseTokenFromHalfsteps

def parse_midi(filename):
    mid = mido.MidiFile(filename)
    notes_at_time = {}  # {time: [note_numbers_on_at_this_time]}

    # We'll track 'note_on' and 'note_off' events
    current_notes = set()
    current_time = 0

    for msg in mid:
        current_time += msg.time
        if msg.type == 'note_on' and msg.velocity > 0:
            current_notes.add(msg.note)
        elif msg.type in ('note_off', 'note_on') and msg.velocity == 0:
            current_notes.discard(msg.note)

        # After processing each event, save current chord if notes are playing
        # We use rounded time to avoid floating point errors (ticks are often float)
        t = round(current_time, 6)
        if current_notes:
            # Only store when notes change
            notes_at_time[t] = sorted(current_notes)

    # For each chord, print the lowest note
    printed_times = set()

    ## TODO: be able to parse non rootnotes
    starting_rootnote = min(notes_at_time[0])
    parsed = []
    for t in sorted(notes_at_time):
        notes = notes_at_time[t]
        # Check if this chord is unique (sometimes sustained chords duplicate by time)
        if tuple(notes) in printed_times:
            continue
        printed_times.add(tuple(notes))

        lowest = min(notes)

        #print(note_number_to_name(lowest))
        inhalfsteps = (lowest-starting_rootnote) % 12
        print(inhalfsteps) # debug code
        parsed.append(inhalfsteps)

    return parsed
